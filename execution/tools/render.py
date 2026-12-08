#!/usr/bin/env python3
"""Generate canonical HTML map and dashboard wrapper from validated artifacts.
Visual fragments must be rendered from the paired data/spec by the author; a
separate reviewer inspects actual visual output. No chart-type engine is implied."""
import argparse, html, json
from pathlib import Path
def read(root,name):return json.loads((root/name).read_text(encoding="utf-8"))
def esc(s):return html.escape(str(s),quote=True)
def payload(x):return esc(json.dumps(x,ensure_ascii=False,sort_keys=True))
def page(title,body):
    return '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>'+esc(title)+'</title><style>body{font:16px system-ui,sans-serif;max-width:1400px;margin:auto;padding:24px;color:#182238}section,article{border:1px solid #d1d5db;padding:16px;margin:16px 0;border-radius:8px}table{border-collapse:collapse;width:100%}td,th{padding:8px;text-align:left;border-bottom:1px solid #ddd;vertical-align:top}small{color:#475569}.notice{font-weight:700;background:#fff4d5;padding:12px}.target,.operational{margin:20px 0}</style></head><body><h1>'+esc(title)+'</h1>'+body+'</body></html>\n'
def build_map(root):
    q=read(root,"questions.json");m=read(root,"metrics.json");f=read(root,"frame.json");rels=read(root,"relations.json");cov=read(root,"coverage.json")
    body='<p>Scope: '+esc(f["map_scope"])+' | '+esc(f["data_mode"])+'</p><h2>Decisions and questions</h2>'
    for d in f["decisions"]:
        body+='<section id="'+esc(d["id"])+'"><h3>'+esc(d["id"]+" "+d["text"])+'</h3><ul>'+''.join('<li><a href="#'+esc(x["id"])+'">'+esc(x["id"]+" "+x["text"])+'</a></li>' for x in q if d["id"] in x["decision_ids"])+'</ul></section>'
    for x in q:
        c=next(y for y in cov if y["question_id"]==x["id"])
        body+='<section id="'+esc(x["id"])+'"><h3>'+esc(x["id"]+" "+x["text"])+'</h3><p>'+esc(x["rationale"])+'</p><p>'+esc(c["design_status"]+" / "+c["actual_status"])+'</p>'+(''.join('<a href="#'+esc(z)+'">'+esc(z)+'</a> ' for z in c["metric_ids"]))+('<p>'+esc(c["gap"]["reason"])+'</p>' if c["gap"] else '')+'</section>'
    body+='<h2>Metric contracts</h2>'
    for x in m:
        body+='<article id="'+esc(x["id"])+'"><h3>'+esc(x["id"]+" "+x["name"])+'</h3><p>'+esc(x["definition"])+'</p><p>Formula: '+esc(x["formula"])+'</p><p>'+esc(x["population"]+" | "+x["grain"]+" | "+x["unit"]+" | "+x["window"]+" | "+x["data_status"])+'</p><ul>'+''.join('<li><a href="#'+esc(z["question_id"])+'">'+esc(z["question_id"])+'</a>: '+esc(z["why"])+' ('+esc(z["answer_type"])+')</li>' for z in x["question_links"])+'</ul></article>'
    body+='<h2>Typed relationships</h2><ul>'+''.join('<li><a href="#'+esc(x["source"])+'">'+esc(x["source"])+'</a> → <a href="#'+esc(x["target"])+'">'+esc(x["target"])+'</a> ['+esc(x["type"])+'] '+esc(x["rationale"])+'</li>' for x in rels)+'</ul>'
    return page("Metric map",body)
def build_dashboard(root):
    q={x["id"]:x for x in read(root,"questions.json")};m={x["id"]:x for x in read(root,"metrics.json")};v={x["id"]:x for x in read(root,"views.json")};layout=read(root,"layout.json"); interactions=read(root,"interactions.json");coverage=read(root,"view-coverage.json")
    body=""
    for branch in ("TARGET","OPERATIONAL"):
        sections=[x for x in layout if x["branch"]==branch]
        if not sections:continue
        body+='<div class="'+branch.lower()+'"><h2>'+esc(branch)+'</h2>'
        if branch=="TARGET":body+='<p class="notice">TARGET PROTOTYPE — demonstration values, where labeled, are NOT ACTUAL PERFORMANCE.</p>'
        for s in sorted(sections,key=lambda x:x["priority"]):
            body+='<section id="'+esc(s["id"])+'"><h3>'+esc(s["title"])+'</h3><p>'+esc(s["rationale"])+'</p>'
            for vid in s["view_ids"]:
                x=v[vid];data=read(root,f"visuals/{vid}.json")
                fragment=(root/f"visuals/{vid}.html").read_text(encoding="utf-8")
                body+='<article id="'+esc(vid)+'" data-ubmf-view="'+esc(vid)+'" data-label="'+esc(x["data_label"])+'"><h4>'+esc(" / ".join(q[z]["text"] for z in x["question_ids"]))+'</h4><p class="notice">'+esc("SYNTHETIC — NOT ACTUAL PERFORMANCE" if x["data_label"]=="illustrative" else "Real-data view")+'</p><p><small>'+esc(data["provenance"])+'</small></p>'+fragment+'<details><summary>Visual and metric contract</summary><pre>'+payload({"view":x,"metrics":[m[z] for z in x["metric_ids"]],"data":data})+'</pre></details></article>'
            body+='</section>'
        body+='</div>'
    body+='<h2>Question-to-view coverage</h2><ul>'+''.join('<li>'+esc(x["question_id"]+" "+x["branch"])+': '+''.join('<a href="#'+esc(z)+'">'+esc(z)+'</a> ' for z in x["view_ids"])+(esc(x["gap"]["reason"]) if x["gap"] else '')+'</li>' for x in coverage)+'</ul><details><summary>Interaction contracts</summary><pre>'+payload(interactions)+'</pre></details>'
    return page("Analytical dashboard",body)
def main():
    p=argparse.ArgumentParser();p.add_argument("root",type=Path);p.add_argument("--map-only",action="store_true");a=p.parse_args()
    (a.root/"metric-map.html").write_text(build_map(a.root),encoding="utf-8")
    if not a.map_only:(a.root/"dashboard.html").write_text(build_dashboard(a.root),encoding="utf-8")
if __name__=="__main__":main()
