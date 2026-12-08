#!/usr/bin/env python3
"""Structural fixtures ONLY. Synthetic reviewer reports test the interface, never independence."""
import argparse, hashlib, json, shutil, subprocess, sys, tempfile, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(ROOT/"tools"))
from validate import Check,core_manifest,review_ids,canonical,digest,write,read
BRIEF="Illustrative task: design a target dashboard for weekly employee assistant adoption. Show the share of eligible employees active during the week; no actual data is provided."
def call(root,*args,expected=(0,2)):
    p=subprocess.run([sys.executable,str(ROOT/"tools/validate.py"),str(root),*map(str,args)],capture_output=True,text=True)
    if p.returncode not in expected:raise AssertionError((p.returncode,p.stdout,p.stderr))
    return p
def sample(root,stop=16,hook=None):
    root.mkdir(parents=True,exist_ok=True);brief=root.parent/"brief.txt";brief.write_text(BRIEF,encoding="utf-8")
    f={"version":"0.5-structured-execution","execution_mode":"STRUCTURED","data_mode":"OPEN","dashboard_intent":"TARGET","audit":False,"map_scope":"Conceptual adoption measurement","brief_sha256":hashlib.sha256(brief.read_bytes()).hexdigest(),"business_profile":"Internal assistant for eligible staff","facts":["No actual data supplied"],"assumptions":["Weekly cadence is specified in the brief"],"decisions":[{"id":"D1","audience":"Product owner","text":"Assess weekly adoption","source":"Brief: weekly employee assistant adoption","in_scope":True,"reason":"Monitor eligible staff usage"}],"requirements":[{"id":"R1","text":"Show weekly eligible active share","source":"Brief: share of eligible employees active during the week","required":True}],"data_constraints":["No actual data"],"mode_rationale":"Future target dashboard with illustrative values"}
    q=[{"id":"Q1","text":"What share of eligible employees uses the assistant during the week?","decision_ids":["D1"],"requirement_ids":["R1"],"priority":"mandatory","source":"Brief: show the share","rationale":"Adoption decision requires a normalized weekly usage measure","parent_question_ids":[],"expected_answer":"Weekly percentage with eligible base context"}]
    common={"entity":"employee","grain":"week","window":"Calendar week","population":"Eligible employees in the declared week","aggregation":"Recompute from eligible employee IDs","role":["outcome"],"data_status":"absent","required_data":["Employee identifier","Eligibility interval","Meaningful use event and timestamp"],"interpretation":{"meaning":"Weekly uptake","limitations":["Usage does not imply impact"],"diagnostics":[]},"sources":["Illustrative brief and declared event contract"],"question_ids":["Q1"],"alternatives_rejected":[]}
    m=[dict(common,id="M1",name="Weekly active penetration",definition="Distinct eligible employees with a meaningful event divided by eligible employees",formula="active eligible employees / eligible employees",unit="percent",kind="ratio",numerator="Distinct eligible active employees",denominator="Distinct eligible employees",priority="essential",question_links=[{"question_id":"Q1","why":"Directly normalizes weekly active employees by the eligible base","answer_type":"direct","limitations":["Zero denominator is undefined"]}]),dict(common,id="M2",name="Eligible base",definition="Distinct eligible employees in the defined week",formula="count distinct eligible employee IDs",unit="employees",kind="count",priority="diagnostic",question_links=[{"question_id":"Q1","why":"Shows denominator context and population size for interpreting the share","answer_type":"diagnostic","limitations":["Does not measure usage alone"]}])]
    cov=[{"question_id":"Q1","metric_ids":["M1","M2"],"design_status":"covered","actual_status":"unavailable","gap":None,"actual_evidence":"No actual sources in the illustrative brief"}]
    def acceptance(ids):return {"scope":"Structural test fixture only; not independent acceptance","checks":[{"id":i,"status":"pass","evidence":"Synthetic test interface record, not analytical evidence"} for i in ids],"verdict":"pass"}
    views=[{"id":"V1","question_ids":["Q1"],"metric_ids":["M1","M2"],"task":"lookup and context","encoding":"KPI and denominator","why":"Exact share with base gives a direct answer","fields":["weekly share","eligible count"],"grain":"week","comparison":"Current illustrative week","unit":"percent and employees","aggregation":"Recompute ratio","missing_state":"Undefined if no eligible employees","alternatives_rejected":[],"data_label":"illustrative","branch":"TARGET","supporting_purpose":"Show eligible population"}]
    for n in range(1,stop+1):
        write(root/f"notes/{n}.json",{"stage":n,"decisions":[{"ids":["D1"],"decision":"Illustrative stage output","rationale":"Exercise the structured interface"}],"alternatives_rejected":[],"assumptions":[],"limitations":["Test fixture only"]})
        files={1:{"frame":f},3:{"questions":q},4:{"route":{"selected":[{"method":"GQM","role":"Question-led design","reason":"Required by decision","source":"UBMF metric design"}],"excluded":[],"decision":"Use question-led selection"}},5:{"metrics":m,"coverage":cov},7:{"relations":[{"source":"M2","target":"M1","type":"calculation","rationale":"Eligible count is the denominator","conditions":"Same population and week"}]},10:{"acceptance":acceptance([f"M{i}" for i in range(1,9)])},11:{"dashboard-plan":{"profile":"monitoring","questions":[{"question_id":"Q1","operation":"lookup","expected_answer":"Share and eligible count","priority":1}],"constraints":["Illustrative values only"]}},12:{"views":views},13:{"layout":[{"id":"L1","title":"Weekly adoption","branch":"TARGET","question_ids":["Q1"],"pattern":"screenfit","rationale":"Single primary question","viewport":"Desktop","priority":1,"view_ids":["V1"]}]},14:{"interactions":[],"view-coverage":[{"question_id":"Q1","branch":"TARGET","view_ids":["V1"],"gap":None}]},16:{"dashboard-acceptance":acceptance([f"D{i}" for i in range(1,10)]+[f"B{i}" for i in range(1,5)])}}
        for key,value in files.get(n,{}).items():write(root/(key+".json"),value)
        if n==10:subprocess.run([sys.executable,str(ROOT/"tools/render.py"),str(root),"--map-only"],check=True)
        if n==15:
            write(root/"visuals/V1.json",{"view_id":"V1","data_label":"illustrative","provenance":"Synthetic example: 40 of 100","values":[{"week":"Example week","active":40,"eligible":100,"share":40}]})
            (root/"visuals/V1.html").write_text("<p><strong>40%</strong> — 40 of 100 eligible employees (illustrative).</p>",encoding="utf-8")
            subprocess.run([sys.executable,str(ROOT/"tools/render.py"),str(root)],check=True)
        if n in {3,6,10,16}:
            call(root,"--packet",n,"--brief",brief)
            c=Check(root,n);c.run(skip_review=True);assert not c.errors,c.errors
            # Deliberately synthetic reviewer report used solely for automated tests.
            write(root/f"review-{n}.json",{"stage":n,"manifest_sha256":digest(canonical(core_manifest(root,n))),"reviewer_id":"TEST-FIXTURE-NOT-INDEPENDENT","isolation":"fresh-context","items":[{"kind":k,"id":i,"verdict":"pass","reason":"Synthetic test record only","action":"Retain fixture"} for k,i in sorted(review_ids(c.d,n))],"verdict":"pass"})
        if hook and hook(root,n,brief):return brief
        call(root,"--stage",n,"--brief",brief,expected=(0,))
    return brief
class Gates(unittest.TestCase):
    def test_full(self):
        with tempfile.TemporaryDirectory() as t:
            root=Path(t)/"ubmf";sample(root)
            self.assertEqual(len((root/"stages.jsonl").read_text().splitlines()),16)
            self.assertIn("SYNTHETIC",(root/"dashboard.html").read_text())
            call(root,"--revisit",3,"--reason","Example new legitimate requirement")
            self.assertFalse((root/"questions.json").exists());self.assertFalse((root/"metrics.json").exists())
    def check_mutation(self,n,mutation,needle):
        with tempfile.TemporaryDirectory() as t:
            root=Path(t)/"ubmf"
            def hook(root,i,brief):
                if i!=n:return False
                mutation(root)
                p=call(root,"--stage",i,"--brief",brief,expected=(1,))
                self.assertIn(needle,p.stdout+p.stderr);return True
            sample(root,n,hook)
    def test_missing_question(self):
        def m(r):
            x=read(r/"metrics.json");x[0]["question_ids"]=["Q999"];x[0]["question_links"][0]["question_id"]="Q999";write(r/"metrics.json",x)
        self.check_mutation(5,m,"return to: stage 3")
    def test_missing_coverage(self):
        def m(r):write(r/"coverage.json",[])
        self.check_mutation(5,m,"return to: stage 5")
    def test_cycle(self):
        def m(r):
            x=read(r/"relations.json");x.append({"source":"M1","target":"M2","type":"calculation","rationale":"Invalid fixture cycle","conditions":"Same week"});write(r/"relations.json",x)
        self.check_mutation(7,m,"calculation graph contains cycle")
    def test_placeholder(self):
        def m(r):
            x=read(r/"questions.json");x[0]["text"]="TODO";write(r/"questions.json",x)
        self.check_mutation(3,m,"placeholder")
    def test_late_question(self):
        def m(r):
            x=read(r/"questions.json");x[0]["text"]="A changed question after sealing";write(r/"questions.json",x)
        self.check_mutation(5,m,"Previously sealed file changed")
    def test_stale_review(self):
        def m(r):
            x=read(r/"review-6.json");x["manifest_sha256"]="0"*64;write(r/"review-6.json",x)
        self.check_mutation(6,m,"Reviewer report is stale")
    def test_reviewer_rejects(self):
        def m(r):
            x=read(r/"review-6.json");x["items"][0]["verdict"]="reject";x["verdict"]="requires-correction";write(r/"review-6.json",x)
        self.check_mutation(6,m,"Independent semantic review did not pass")
    def test_dashboard_drift(self):
        def m(r):
            with (r/"dashboard.html").open("a") as f:f.write("manual edit")
        self.check_mutation(15,m,"not generated from current canonical artifacts")
if __name__=="__main__":
    if len(sys.argv)==3 and sys.argv[1]=="--example":
        out=Path(sys.argv[2]);sample(out/"ubmf")
        (out/"README.txt").write_text("Synthetic structural example. All review records are TEST-FIXTURE-NOT-INDEPENDENT; they test the gate interface and are NOT independent reviews or evidence of analytical quality. Never reuse the reports on customer work.\n",encoding="utf-8")
    else:unittest.main()
