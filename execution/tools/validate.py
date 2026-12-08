#!/usr/bin/env python3
"""UBMF structural gates. This is not a semantic reviewer or a trusted sandbox."""
import argparse, datetime, hashlib, json, re, shutil, sys
from pathlib import Path
from jsonschema import Draft202012Validator

VERSION = "0.5-structured-execution"
HERE = Path(__file__).resolve().parent.parent
SCHEMAS = HERE / "schemas"
INTRO = {1:["frame"],2:[],3:["questions"],4:["route"],5:["metrics","coverage"],
         6:[],7:["relations"],8:[],9:[],10:["acceptance"],11:["dashboard-plan"],
         12:["views"],13:["layout"],14:["interactions","view-coverage"],15:[],
         16:["dashboard-acceptance"]}
EDIT = {2:{"frame.json"},6:{"metrics.json","coverage.json"},
        8:{"metrics.json","coverage.json"},9:{"metrics.json"}}
REVIEWS = {3,6,10,16}
STAGES = {1:"Frame",2:"Characterize",3:"Define questions",4:"Route",
          5:"Specify",6:"Reconcile",7:"Relate",8:"Verify data",9:"Interpret",
          10:"Map review",11:"Dashboard task abstraction",12:"Visual selection",
          13:"Composition",14:"Interactions and coverage",15:"Render",16:"Dashboard review"}
PLACEHOLDER = re.compile(r"^\s*(?:TBD|TODO|FIXME|N/?A|\.{3}|не заполнено|заглушка)\s*[.!]?\s*$",re.I)
def canonical(x):
    return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(",",":")).encode("utf-8")
def digest(x): return hashlib.sha256(x).hexdigest()
def sha(p): return digest(p.read_bytes())
def read(p): return json.loads(p.read_text(encoding="utf-8"))
def write(p,x):
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
def filehashes(root,names): return {n:sha(root/n) for n in sorted(names)}
def norm(s): return " ".join(re.findall(r"\w+",s.casefold()))
def now(): return datetime.datetime.now(datetime.timezone.utc).isoformat()
def schema(name): return read(SCHEMAS/(name+".schema.json"))
def schema_errors(name,value):
    return sorted(Draft202012Validator(schema(name)).iter_errors(value),key=lambda e:str(list(e.path)))
def owned(n):
    names={k+".json" for i in range(1,n+1) for k in INTRO[i]}
    names|={f"notes/{i}.json" for i in range(1,n+1)}
    names|={f"review-{i}.json" for i in REVIEWS if i<=n}
    if n>=10: names.add("metric-map.html")
    if n>=15: names.add("dashboard.html")
    return names
def names_for(root,n):
    names=owned(n)
    if n>=15 and (root/"views.json").is_file():
        for v in read(root/"views.json"):
            for ext in ("json","html"):
                names.add(f"visuals/{v['id']}.{ext}")
    return names
def core_manifest(root,n):
    # Author notes, stage history and previous reviewer comments are excluded.
    names={k+".json" for i in range(1,n+1) for k in INTRO[i]}
    if n>=10: names.add("metric-map.html")
    if n>=15: names |= names_for(root,n)-owned(n); names.add("dashboard.html")
    return {"version":VERSION,"stage":n,"brief_sha256":read(root/"frame.json")["brief_sha256"],
            "files":filehashes(root,names),"reviewer_policy_sha256":sha(HERE/"SEMANTIC_REVIEWER.md"),"review_schema_sha256":sha(SCHEMAS/"review.schema.json")}
def review_ids(d,n):
    q=d.get("questions",[]); m=d.get("metrics",[])
    result={("question",x["id"]) for x in q}
    result|={("decision",x["id"]) for x in d["frame"]["decisions"]}
    result|={("requirement",x["id"]) for x in d["frame"]["requirements"]}
    if n>=6:
        result|={("metric",x["id"]) for x in m}
        result|={("link",x["id"]+"/"+z) for x in m for z in x["question_ids"]}
    if n>=10:
        result|={("relation",str(i+1)) for i,_ in enumerate(d.get("relations",[]))}
    if n>=16:
        result|={("view",v["id"]) for v in d.get("views",[])}
        result|={("section",v["id"]) for v in d.get("layout",[])}
        result|={("interaction",v["id"]) for v in d.get("interactions",[])}
    return result|{("overall","overall")}

class Check:
    def __init__(self,root,n): self.root=root;self.n=n;self.errors=[];self.warnings=[];self.d={}
    def err(self,stage,msg,action): self.errors.append((stage,msg,action))
    def warn(self,stage,msg,action): self.warnings.append((stage,msg,action))
    def load(self,name,path,stage):
        try:
            x=read(self.root/path)
            es=schema_errors(name,x)
            for e in es: self.err(stage,f"{path} at {list(e.path)}: {e.message}","Correct this stage's artifact using its schema; revisit its owning stage if already sealed.")
            def walk(x,p=""):
                if isinstance(x,str) and (not x.strip() or PLACEHOLDER.match(x)):
                    self.err(stage,f"{path}{p}: placeholder or empty string","Provide substantive content or an explicit, justified gap; do not invent evidence.")
                elif isinstance(x,list):
                    for i,v in enumerate(x): walk(v,p+f"/{i}")
                elif isinstance(x,dict):
                    for k,v in x.items(): walk(v,p+"/"+k)
            walk(x)
            return x
        except (OSError,ValueError,KeyError) as e:
            self.err(stage,f"{path}: {e}","Create or repair the required artifact at this stage.")
    def run(self,skip_review=False):
        d=self.d;n=self.n
        for i in range(1,n+1):
            for k in INTRO[i]:
                d[k]=self.load("acceptance" if k=="dashboard-acceptance" else k,k+".json",i)
            note=self.load("stage-note",f"notes/{i}.json",i)
            if isinstance(note,dict) and note.get("stage")!=i: self.err(i,"Note stage mismatch","Record the actual stage decisions.")
        # Previous review records are snapshot-bound at their own gates, not compared to later revisions.
        for i in REVIEWS:
            if i<n: self.load("review",f"review-{i}.json",i)
        for i in range(n+1,17):
            for k in INTRO[i]:
                if (self.root/(k+".json")).exists(): self.err(n,f"Future-stage artifact {k}.json exists before gate {n}","Remove/archive premature output; finish the current gate first.")
        if self.errors: return
        f=d["frame"]; q=d.get("questions",[]);m=d.get("metrics",[]);v=d.get("views",[])
        if n>=2 and f["dashboard_intent"]=="OPERATIONAL" and f["data_mode"]!="STRICT":self.err(2,"Operational-only dashboard requires STRICT actual data","Set STRICT, or declare BOTH and separate target/operational branches.")
        if n>=2 and f["dashboard_intent"]=="BOTH" and f["data_mode"] not in {"MIXED","STRICT"}:self.err(2,"BOTH requires separate target and actual data scopes","Declare MIXED or explicitly constrained STRICT; operational values must be actual.")
        def index(rows,key,stage):
            result={}
            for row in rows:
                x=row[key]
                if x in result: self.err(stage,f"Duplicate {key}: {x}","Reconcile duplicates or assign stable unique IDs.")
                result[x]=row
            return result
        D=index(f["decisions"],"id",1); R=index(f["requirements"],"id",1)
        Q=index(q,"id",3);M=index(m,"id",5);V=index(v,"id",12)
        def refs(values,known,stage,subject,action):
            for x in values:
                if x not in known: self.err(stage,f"{subject}: unknown reference {x}",action)
        def dup(rows,key,stage):
            seen={}
            for row in rows:
                z=key(row)
                if z in seen: self.err(stage,f"Duplicate {row['id']} and {seen[z]}","Reconcile equivalent definitions; preserve genuinely different scopes.")
                seen[z]=row["id"]
        if n>=3:
            dup(q,lambda x:norm(x["text"]),3)
            for x in q:
                refs(x["decision_ids"],D,3,x["id"],"Derive the question from an in-scope decision.")
                refs(x["requirement_ids"],R,3,x["id"],"Trace to the brief or explain a derived question.")
                refs(x["parent_question_ids"],Q,3,x["id"],"Repair parent question links.")
                if not any(D[z]["in_scope"] for z in x["decision_ids"] if z in D): self.err(3,x["id"]+" serves no in-scope decision","Derive a necessary question or remove it.")
            for z,x in D.items():
                if x["in_scope"] and not any(z in y["decision_ids"] for y in q): self.err(3,f"{z} has no question","Derive a question from the decision or justify exclusion by revisiting frame.")
            for z,x in R.items():
                if x["required"] and not any(z in y["requirement_ids"] and y["priority"]=="mandatory" for y in q): self.err(3,f"{z} lacks a mandatory question","Re-read the brief; derive an independent mandatory question.")
            self.cycles([(x["id"],y) for x in q for y in x["parent_question_ids"]],3,"question hierarchy")
        if n>=5:
            dup(m,lambda x:tuple(norm(x[k]) for k in ("definition","formula","entity","population","grain","unit","window","aggregation"))+(tuple(sorted(norm(z) for z in x.get("exclusions",[]))),),5)
            for x in m:
                mid=x["id"];linkids=[z["question_id"] for z in x["question_links"]]
                refs(x["question_ids"],Q,3,mid,"Check the existing question registry; remove the metric if no decision needs it. Revisit stage 3 only for an independently justified missing question.")
                if sorted(linkids)!=sorted(x["question_ids"]): self.err(5,mid+" requires one rationale per question link","Justify each link independently or remove unsupported links/metric.")
                for z in x["question_ids"]:
                    if z in Q and norm(x["name"])==norm(Q[z]["text"]): self.warn(3,f"{mid}/{z}: identical metric name and question","Check whether the question was independently derived; do not add filler.")
            if q and .8<=len(m)/len(q)<=1.25: self.warn(3,"Question-to-metric count near 1:1","Diagnostic only. Never change counts to satisfy a ratio; review question necessity.")
            cov=index(d["coverage"],"question_id",5)
            refs(cov,Q,5,"coverage","Repair coverage references.")
            for z,x in Q.items():
                if z not in cov:
                    self.err(5,f"{z} lacks coverage","Select a justified metric or document a gap.");continue
                c=cov[z];refs(c["metric_ids"],M,5,z,"Select existing justified metrics or a gap.")
                expected={x["id"] for x in m if z in x["question_ids"]}
                if set(c["metric_ids"])!=expected: self.err(5,z+" coverage differs from metric links","Reconcile the registry and coverage; remove unsupported links.")
                if c["design_status"]=="covered" and not expected: self.err(5,z+" claimed covered without metrics","Provide metrics or a justified gap.")
                if c["design_status"]=="gap" and c["gap"] is None: self.err(5,z+" has no gap rationale","Document the missing answer, permission and source.")
                if n>=10 and x["priority"]=="mandatory" and c["design_status"]=="gap" and not (c["gap"] and c["gap"]["allowed"]): self.err(5,z+" mandatory design gap not allowed","Resolve the requirement or report incomplete; do not claim pass.")
                if n>=8 and c["actual_status"]=="supported" and not any(M[k]["data_status"]=="confirmed" for k in c["metric_ids"] if k in M): self.err(8,z+" actual support without confirmed metric","Verify data or downgrade actual readiness.")
        if n>=7:
            rel=d["relations"]
            for x in rel: refs([x["source"],x["target"]],M,7,"relation","Use existing metric IDs; distinguish calculation from hypotheses.")
            self.cycles([(x["source"],x["target"]) for x in rel if x["type"]=="calculation"],7,"calculation graph")
            keys=[(x["source"],x["target"],x["type"]) for x in rel]
            if len(set(keys))!=len(keys): self.err(7,"Duplicate relations","Remove redundant edges.")
        if n>=10:
            self.accept(d["acceptance"],10)
            if f["dashboard_intent"] in {"OPERATIONAL","BOTH"}:
                for x in d["coverage"]:
                    if x["question_id"] in Q and Q[x["question_id"]]["priority"]=="mandatory" and x["actual_status"]!="supported" and not (x["gap"] and x["gap"]["allowed"]):
                        self.err(8,x["question_id"]+" required actual answer unsupported","Verify sources or obtain permitted gap; never fabricate.")
            self.check_render("metric-map.html",10)
        if n>=11:
            if f["dashboard_intent"]=="NONE": self.err(11,"Dashboard not requested","Stop at map review.")
            plan=index(d["dashboard-plan"]["questions"],"question_id",11)
            refs(plan,Q,11,"dashboard plan","Use reviewed question IDs.")
            for x in q:
                if x["priority"]=="mandatory" and x["id"] not in plan: self.err(11,x["id"]+" missing dashboard plan","Include the mandatory question or record an explicit permitted gap in view coverage.")
        if n>=12:
            branches={"TARGET","OPERATIONAL"} if f["dashboard_intent"]=="BOTH" else {f["dashboard_intent"]}
            for x in v:
                refs(x["question_ids"],Q,12,x["id"],"Use existing questions or remove the visual.")
                refs(x["metric_ids"],M,12,x["id"],"Use reviewed metrics; revisit map for new ones.")
                if x["branch"] not in branches: self.err(12,x["id"]+" wrong dashboard branch","Respect declared dashboard intent.")
                if x["branch"]=="OPERATIONAL":
                    if x["data_label"]!="real": self.err(12,x["id"]+" synthetic operational visual","Use verified actual data or truthful no-data state.")
                    if any(M[k]["data_status"]!="confirmed" for k in x["metric_ids"] if k in M): self.warn(12,x["id"]+" contains unavailable metrics","Review truthful no-data state; never display fabricated actual values.")
                if x["metric_ids"] and not all(any(qid in M[mid]["question_ids"] for mid in x["metric_ids"] if mid in M) for qid in x["question_ids"]): self.err(12,x["id"]+" question/metric trace inconsistent","Use metrics that answer the declared question; remove unsupported visual.")
        if n>=13:
            L=index(d["layout"],"id",13);counts={}
            for x in L.values():
                refs(x["question_ids"],Q,13,x["id"],"Use reviewed questions.")
                refs(x["view_ids"],V,13,x["id"],"Use reviewed visual IDs.")
                for z in x["view_ids"]:
                    counts[z]=counts.get(z,0)+1
                    if z in V and V[z]["branch"]!=x["branch"]: self.err(13,z+" branch differs from section","Separate TARGET and OPERATIONAL layouts.")
                    if z in V and not set(V[z]["question_ids"]).issubset(x["question_ids"]): self.err(13,z+" question not in section","Align section purpose and visual question IDs.")
            for z in V:
                if counts.get(z)!=1:self.err(13,z+" must occur in exactly one layout section","Place the visual once or create distinct justified visual IDs.")
        if n>=14:
            index(d["interactions"],"id",14)
            for x in d["interactions"]:
                refs([x["source_view"]]+x["target_views"],V,14,x["id"],"Connect reviewed visual IDs or remove interaction.")
                if x["source_view"] in V and any(V[z]["branch"]!=V[x["source_view"]]["branch"] for z in x["target_views"] if z in V): self.err(14,x["id"]+" crosses actual/demo branches","Keep branch filters separate.")
            rows=d["view-coverage"]; cv={(x["question_id"],x["branch"]):x for x in rows}
            if len(cv)!=len(rows): self.err(14,"Duplicate question/branch coverage","Deduplicate coverage.")
            for (z,b),c in cv.items():
                refs([z],Q,14,"view coverage","Use reviewed question IDs.")
                refs(c["view_ids"],V,14,z,"Use reviewed visual IDs.")
                expected={x["id"] for x in v if z in x["question_ids"] and b==x["branch"]}
                if set(c["view_ids"])!=expected:self.err(14,f"{z}/{b} view coverage mismatch","Reconcile visual links and coverage.")
            for z,x in Q.items():
                if x["priority"]=="mandatory":
                    for b in branches:
                        c=cv.get((z,b))
                        if not c or (not c["view_ids"] and not(c["gap"] and c["gap"]["allowed"])):self.err(14,f"{z}/{b} has no visual or permitted gap","Design a view answering the question or document the authorized gap.")
        if n>=15:
            for x in v:
                path=f"visuals/{x['id']}.json"; data=self.load("visual-data",path,15)
                if isinstance(data,dict):
                    if data["view_id"]!=x["id"] or data["data_label"]!=x["data_label"]:self.err(15,path+" label/ID mismatch","Regenerate from reviewed visual spec.")
                    if x["branch"]=="TARGET" and not data["values"]:self.err(15,x["id"]+" empty target data","Populate representative demo or verified examples, or revisit explicit restriction and coverage.")
                html=self.root/f"visuals/{x['id']}.html"
                if not html.is_file() or not html.read_text(encoding="utf-8").strip():self.err(15,x["id"]+" missing rendered fragment","Render from the canonical visual specification and data.")
            self.check_render("dashboard.html",15)
        if n>=16:self.accept(d["dashboard-acceptance"],16)
        if n in REVIEWS and not skip_review and not self.errors:
            rv=self.load("review",f"review-{n}.json",n)
            if rv and not self.errors:
                expected=digest(canonical(core_manifest(self.root,n)))
                if rv["stage"]!=n or rv["manifest_sha256"]!=expected:self.err(n,"Reviewer report is stale or for a different packet","Launch fresh reviewer on the exact current packet; do not rewrite verdict.")
                if rv["isolation"]!="fresh-context":self.err(n,"Independent reviewer unavailable","Stop gate; request independent review, do not substitute self-review.")
                required=review_ids(d,n); seen=[(x["kind"],x["id"]) for x in rv["items"]]
                if set(seen)!=required or len(seen)!=len(set(seen)):self.err(n,"Review is missing, duplicate or contains unexpected item IDs","Review every required item independently, including each metric/question link.")
                if rv["verdict"]!="pass" or any(x["verdict"]!="pass" for x in rv["items"]):self.err(n,"Independent semantic review did not pass","Resolve concerns by returning to owning stage or remove unsupported question/metric/view. Obtain new review.")
    def cycles(self,edges,stage,label):
        graph={}
        for a,b in edges:graph.setdefault(a,[]).append(b)
        active=set();done=set()
        def visit(x):
            if x in active:return True
            if x in done:return False
            active.add(x)
            if any(visit(y) for y in graph.get(x,[])):return True
            active.remove(x);done.add(x);return False
        if any(visit(x) for x in graph if x not in done):self.err(stage,label+" contains cycle","Remove invalid circular links; retain only justified relationships.")
    def accept(self,a,n):
        if a["verdict"]!="pass" or any(c["status"] in {"requires-correction","unverified"} for c in a["checks"]):self.err(n,"Acceptance is not pass","Resolve mandatory defects or report incomplete; do not claim accepted.")
        required={f"M{i}" for i in range(1,9)} if n==10 else {f"D{i}" for i in range(1,10)}|{f"B{i}" for i in range(1,5)}
        seen=[c["id"] for c in a["checks"]]
        if not required.issubset(seen) or len(seen)!=len(set(seen)):self.err(n,"Acceptance checks incomplete or duplicate","Record every applicable rubric ID, justified not-applicable entries and evidence.")
    def check_render(self,name,n):
        try:
            from render import build_map,build_dashboard
            expected=build_map(self.root) if name=="metric-map.html" else build_dashboard(self.root)
            if (self.root/name).read_text(encoding="utf-8")!=expected:self.err(n,name+" not generated from current canonical artifacts","Run render.py again; do not edit generated HTML directly.")
        except (OSError,ValueError,KeyError) as e:self.err(n,f"{name}: {e}","Render current artifacts using render.py.")
    def report(self):
        for level,items in (("ERROR",self.errors),("WARNING",self.warnings)):
            for stage,msg,action in items:print(f"{level}: {msg}\n  return to: stage {stage} ({STAGES[stage]})\n  action: {action}")
        return 1 if self.errors else 2 if self.warnings else 0

def control(root): return root.parent / ("."+root.name+"-control")
def history(root):
    p=root/"stages.jsonl"; events=[];active={};prev=""
    if not p.exists():return events,active
    for line in p.read_text(encoding="utf-8").splitlines():
        x=json.loads(line)
        if schema_errors("stage-event",x):raise ValueError("Invalid stage-event schema")
        if x["previous"]!=prev:raise ValueError("Broken journal hash chain")
        snap=control(root)/"snapshots"/x["snapshot"]
        if not re.fullmatch(r"[a-f0-9]{64}",x["snapshot"]) or digest(canonical(x["files"]))!=x["snapshot"]:raise ValueError("Invalid snapshot ID")
        if filehashes(snap,x["files"])!=x["files"]:raise ValueError("Snapshot changed")
        if x["event"]=="complete":
            if x["stage"]!=len(active)+1:raise ValueError("Invalid completed stage sequence")
            active[x["stage"]]=x
        else:
            if x["stage"]>len(active)+1:raise ValueError("Invalid revisit stage")
            active={i:y for i,y in active.items() if i<x["stage"]}
        events.append(x);prev=digest(canonical(x))
    return events,active
def archive(root,names):
    hashes=filehashes(root,names); sid=digest(canonical(hashes));dest=control(root)/"snapshots"/sid
    for n in hashes:
        p=dest/n;p.parent.mkdir(parents=True,exist_ok=True)
        if p.exists() and sha(p)!=hashes[n]:raise ValueError("Existing snapshot modified")
        if not p.exists():shutil.copyfile(root/n,p)
    dest.mkdir(parents=True,exist_ok=True)
    return sid,hashes
def event(root,events,n,kind,note,sid,hashes,result):
    x={"stage":n,"event":kind,"timestamp":now(),"note":note,"snapshot":sid,"files":hashes,
       "previous":digest(canonical(events[-1])) if events else "","validation":result}
    with (root/"stages.jsonl").open("a",encoding="utf-8") as out:out.write(json.dumps(x,ensure_ascii=False,separators=(",",":"))+"\n")
def guard(root,n,active,check):
    if n!=len(active)+1:check.err(max(1,min(n,len(active)+1)),"Gate is not next in sequence","Complete the preceding gate or explicitly revisit the affected stage.");return
    if active:
        prior=active[len(active)]; previous=control(root)/"snapshots"/prior["snapshot"]
        for p,h in prior["files"].items():
            if not (root/p).is_file():
                owner=next((i for i in range(1,n) if p in owned(i)),15 if p.startswith("visuals/") else n)
                check.err(owner,"Previously sealed file removed: "+p,f"Restore it or use --revisit {owner}.");continue
            if sha(root/p)==h:continue
            if p not in EDIT.get(n,set()):
                owner=next((i for i in range(1,n) if p in owned(i)),15 if p.startswith("visuals/") else n)
                check.err(owner,"Previously sealed file changed: "+p,f"Use --revisit {owner}; do not overwrite earlier approved questions or decisions.")
            elif n in {8,9} and p=="metrics.json":
                def stripped(path):
                    x=read(path);allowed={"data_status"} if n==8 else {"interpretation"}
                    return [{k:v for k,v in m.items() if k not in allowed} for m in x]
                if stripped(root/p)!=stripped(previous/p):check.err(5,"Metric semantics changed after review","Revisit stage 5 and obtain a new metric review; stage 8/9 only update readiness/interpretation.")
def main():
    p=argparse.ArgumentParser();p.add_argument("root",type=Path);g=p.add_mutually_exclusive_group(required=True);g.add_argument("--stage",type=int,choices=range(1,17));g.add_argument("--packet",type=int,choices=sorted(REVIEWS));g.add_argument("--revisit",type=int,choices=range(1,17));p.add_argument("--brief",type=Path);p.add_argument("--reason");p.add_argument("--check-only",action="store_true");args=p.parse_args();root=args.root.resolve();root.mkdir(parents=True,exist_ok=True)
    events,active=history(root)
    if args.revisit:
        n=args.revisit
        if not args.reason or n>len(active)+1:raise ValueError("Revisit requires reason and an existing/next stage")
        # Archive current managed files, then restore the last valid predecessor.
        managed=set()
        for i in range(1,17):managed|=owned(i)
        managed|={str(x.relative_to(root)).replace("\\","/") for x in (root/"visuals").glob("*") if x.is_file()}
        existing={x for x in managed if (root/x).is_file()}
        sid,hashes=archive(root,existing)
        target=active.get(n-1);keep=target["files"] if target else {}
        for x in existing-set(keep):(root/x).unlink()
        if target:
            for x in keep:
                dest=root/x;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(control(root)/"snapshots"/target["snapshot"]/x,dest)
        event(root,events,n,"revisit",args.reason,sid,hashes,"revisit")
        print(f"Revisited stage {n}; archived current managed files; downstream gates invalidated.");return 0
    n=args.stage or args.packet;check=Check(root,n);guard(root,n,active,check)
    if not check.errors:check.run(skip_review=bool(args.packet))
    if args.brief:
        if not args.brief.is_file() or not (root/"frame.json").is_file() or sha(args.brief)!=read(root/"frame.json")["brief_sha256"]:check.err(1,"Brief hash mismatch","Use original customer brief bytes; revisit frame if requirements change.")
    elif n==1 or args.packet:check.err(1,"Original brief required","Supply --brief <original brief file>.")
    rc=check.report()
    if rc==1:return rc
    if args.packet:
        manifest=core_manifest(root,n);mh=digest(canonical(manifest));dest=control(root)/"packets"/mh
        for name in manifest["files"]:
            target=dest/name;target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(root/name,target)
        shutil.copyfile(args.brief,dest/"customer-brief")
        shutil.copyfile(HERE/"SEMANTIC_REVIEWER.md",dest/"SEMANTIC_REVIEWER.md")
        write(dest/"manifest.json",manifest)
        write(dest/"required-review-items.json",[{"kind":k,"id":z} for k,z in sorted(review_ids(check.d,n))])
        shutil.copyfile(SCHEMAS/"review.schema.json",dest/"review.schema.json")
        print(f"REVIEW PACKET: {dest}\nmanifest_sha256: {mh}\nLaunch fresh isolated reviewer with this packet only. Save its unchanged report as review-{n}.json.");return rc
    if not args.check_only:
        names=names_for(root,n);sid,hashes=archive(root,names)
        event(root,events,n,"complete",args.reason or "Structural gate passed; see stage note and review where required.",sid,hashes,"warning" if rc==2 else "pass")
        print(f"SEALED stage {n}: {sid}")
    return rc
if __name__=="__main__":
    try:sys.exit(main())
    except (OSError,ValueError,KeyError,TypeError) as e:
        print(f"ERROR: {e}\n  action: restore valid artifacts/journal; do not claim gate passed.",file=sys.stderr);sys.exit(1)
