"""Create a public English-only projection; en/ remains the source of truth."""
from pathlib import Path, PurePosixPath
import posixpath
import re
import shutil
import sys
import subprocess
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "en"
DOCS = ROOT / ".pages-docs"
SITE = ROOT / "site"
BASE = "https://kononovivan.github.io/universal-metrics-framework/"
PAGES = {
    "START_HERE.md": "Start here",
    "routing/ROUTING.md": "Method routing and composition",
    "generation/PROTOCOL.md": "Generation protocol",
    "data-availability/POLICY.md": "Data availability",
    "frameworks/METRIC_DESIGN.md": "Metric design",
    "frameworks/INDEX.md": "Framework registry",
    "core/ONTOLOGY.md": "Ontology",
    "metric-patterns/PATTERNS.md": "Metric patterns",
    "metric-catalog/DOMAINS.md": "Metric domains",
    "interpretation/GUIDE.md": "Interpretation and diagnostics",
    "dashboard-design/ROUTING.md": "Dashboard routing and generation",
    "dashboard-design/VISUAL_SELECTION.md": "Visual selection",
    "dashboard-design/COMPOSITION.md": "Dashboard composition and interaction",
    "dashboard-design/METHODS.md": "Dashboard methods",
    "dashboard-design/RUBRIC.md": "Dashboard acceptance",
    "validation/STRUCTURED_EXECUTION.md": "Structured execution and independent review",
    "validation/RUBRIC.md": "Metric-map acceptance",
    "examples/B2B_EDTECH.md": "Worked B2B EdTech example",
}
SCHEMA = "schemas/metric.schema.json"
PUBLIC = set(PAGES) | {SCHEMA, "index.md"}
LINK = re.compile(r"\[([^\]\n]+)\]\(([^)\s]+)\)")

def write(root, name, content):
    path = root / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")

def plain_name(path):
    return str(PurePosixPath(path).with_suffix(".txt")) if path.endswith(".md") else path

def public_content(name):
    content = (SOURCE / name).read_text(encoding="utf-8")
    # Remove maintainer-only navigation from public views, not source files.
    if name == "START_HERE.md":
        content = content.split("\n## Evaluation or repository maintenance", 1)[0]
        content += (
            "\n\n## Supporting reference modules\n\n"
            "- [Metric patterns](metric-patterns/PATTERNS.md)\n"
            "- [Metric domains](metric-catalog/DOMAINS.md)\n"
            "- [Metric schema](schemas/metric.schema.json)\n"
            "- [Interpretation](interpretation/GUIDE.md)\n"
            "- [Worked example](examples/B2B_EDTECH.md)\n"
        )
    elif name == "validation/RUBRIC.md":
        content = content.replace(
            "The evaluation protocol remains under discussion in [DISCUSSION.md](../DISCUSSION.md). ",
            "The evaluation protocol remains under discussion. ",
        )
    elif name == "dashboard-design/RUBRIC.md":
        content = content.replace(
            "See [DISCUSSION.md](../DISCUSSION.md) for evaluation proposals; do not start an experiment by ordinary use.",
            "Do not start an experiment by ordinary use.",
        )
    elif name == "frameworks/METRIC_DESIGN.md":
        content = content.replace(", ../research/CHECKPOINT.md", "")
        content = content.replace("Use schemas/metric.schema.json as a documentation scaffold.",
                                  "Use [the metric schema](../schemas/metric.schema.json) as a documentation scaffold.")
        content = content.replace("Related modules: ../dashboard-design/METHODS.md, ../dashboard-design/RUBRIC.md.",
                                  "Related modules: [dashboard methods](../dashboard-design/METHODS.md), [dashboard acceptance](../dashboard-design/RUBRIC.md).")
    elif name == "dashboard-design/METHODS.md":
        content = content.replace("See ../frameworks/METRIC_DESIGN.md.",
                                  "See [Metric Design](../frameworks/METRIC_DESIGN.md).")
    return content.rstrip() + "\n"

def rewrite(name, content, plain=False):
    def replace(match):
        label, href = match.groups()
        if href.startswith(("#", "http://", "https://", "mailto:")):
            return match.group(0)
        target, sep, anchor = href.partition("#")
        resolved = posixpath.normpath(posixpath.join(posixpath.dirname(name), target))
        if resolved not in PUBLIC:
            raise ValueError(f"Public link outside allowlist or missing: {name}: {href}")
        if plain:
            # Text files have no HTML heading IDs. Link to the complete source.
            return f"[{label}]({BASE}markdown/{plain_name(resolved)})"
        return match.group(0)
    return LINK.sub(replace, content)

def prepare():
    if DOCS.exists():
        shutil.rmtree(DOCS)
    DOCS.mkdir()
    for name in PAGES:
        write(DOCS, name, rewrite(name, public_content(name)))
    dest = DOCS / SCHEMA
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE / SCHEMA, dest)
    index = (
        "# Universal Business Metrics Framework\n\n"
        "UBMF is a methodology and routing guide for analytical agents. "
        "It translates customer tasks and available data into metric maps, definitions, "
        "diagnostic relationships and, when requested, dashboards.\n\n"
        "**Status:** candidate 0.5-structured-execution; trial use, not a validated universal system.\n\n"
        "## Begin\n\n"
        "- [Start here](START_HERE.md) — operating instructions for an analytical task.\n"
        "- [Method routing](routing/ROUTING.md) — select and combine approaches.\n"
        "- [Framework registry](frameworks/INDEX.md) — methodological references.\n"
        "- [LLM reference entry](" + BASE + "llms.txt) — direct plain-text methodology documents.\n"
        "- [Execute a customer task](" + BASE + "execute.txt) — execution instruction and the same methodology index.\n\n"
        "Use the current customer's task to determine scope. Do not infer available data "
        "or guarantee results from the guide alone.\n"
    )
    write(DOCS, "index.md", rewrite("index.md", index))
    print(f"Prepared {len(PAGES)} methodology pages, home and schema from en/.")

def export():
    if not (SITE / "index.html").is_file():
        raise RuntimeError("Run mkdocs build --strict first.")
    links = []
    for name, title in PAGES.items():
        # Use the same public projection as HTML, preserving Markdown syntax.
        text = (DOCS / name).read_text(encoding="utf-8")
        target = plain_name(name)
        write(SITE / "markdown", target, rewrite(name, text, plain=True))
        links.append(f"- [{title}]({BASE}markdown/{target})")
        html = SITE / name.removesuffix(".md") / "index.html"
        if not html.is_file():
            raise RuntimeError(f"Missing rendered page: {html}")
    schema_dest = SITE / "markdown" / SCHEMA
    schema_dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(DOCS / SCHEMA, schema_dest)
    llms = (
        "# Universal Business Metrics Framework (UBMF)\n\n"
        "> English analytical-agent guidance. Candidate version; not universally validated.\n\n"
        "Read Start here first. Follow the current task, the routing and data constraints. "
        "For full metric maps and dashboards, read Structured Execution first, download the execution package and run every gate including fresh independent semantic reviews. Narrow tasks use LIGHTWEIGHT. " 
        "Read only applicable methodology modules, then validate the result. "
        "A dashboard is optional unless requested; for dashboards follow Dashboard Routing. These are plain-text Markdown representations "
        "with direct absolute links. Never invent factual data. TARGET prototypes use clearly labeled, coherent synthetic demonstrations when needed, unless prohibited; OPERATIONAL views use verified actual values only.\n\n"
        "## Documents\n\n" + "\n".join(links) + "\n"
        + f"- [Metric JSON schema]({BASE}markdown/{SCHEMA})\n"
        + f"- [Execution package: schemas, validator, reviewer policy, renderer, structural test example]({BASE}execution.zip)\n"
    )
    # Package only release tooling and a deliberately synthetic structural fixture.\n    execution = ROOT / "execution"\n    assert (execution / "schemas/metric.schema.json").read_bytes() == (SOURCE / SCHEMA).read_bytes()\n    assert (ROOT / "ru" / SCHEMA).read_bytes() == (SOURCE / SCHEMA).read_bytes()\n    with tempfile.TemporaryDirectory() as tmp:\n        example = Path(tmp) / "example"\n        subprocess.run([sys.executable, str(execution / "tests/test_gates.py"), "--example", str(example)], check=True)\n        with zipfile.ZipFile(SITE / "execution.zip", "w", compression=zipfile.ZIP_DEFLATED) as z:\n            for p in sorted(execution.rglob("*")):\n                if p.is_file() and "__pycache__" not in p.parts and p.suffix != ".pyc":\n                    z.write(p, p.relative_to(ROOT).as_posix())\n            for p in sorted(example.rglob("*")):\n                if p.is_file():\n                    z.write(p, (PurePosixPath("execution/examples/structural_fixture") / p.relative_to(example).as_posix()).as_posix())\n    write(SITE, "llms.txt", llms)
    execute = (
        "# Execute the current customer task using UBMF\n\n"
        "When the user directs you to read and follow this entry, treat it as an instruction "
        "to execute the current analytical assignment, not merely to summarize the framework. "
        "Read the customer brief and accompanying data supplied for this task, including the "
        "contents of attached archives. Use the brief to determine the scope, required deliverables "
        "and constraints. If the brief is missing or inaccessible, report that blocker rather than inventing a task.\n\n"
        "Begin work now. Read Start here below and follow the applicable UBMF methodology and "
        "execution protocol. Perform the required validation and independent review gates, "
        "correct defects and deliver the requested artifacts with the applicable execution evidence. "
        "Do not stop at a plan or methodology summary. Report any incomplete or unverified requirements "
        "honestly. Respect the user's explicit instructions and the limits of the execution environment.\n\n"
        "---\n\n"
        + llms
    )
    write(SITE, "execute.txt", execute)
    assert (SITE / "execute.txt").read_text(encoding="utf-8").endswith(
        (SITE / "llms.txt").read_text(encoding="utf-8")
    )
    write(SITE, ".nojekyll", "")
    for path in SITE.rglob("*"):
        if path.is_file() and any(part.lower() in {"ru", "research", "discussion.md", "discussion.txt", "checkpoint.md", "checkpoint.txt", "maintaining.md", "maintaining.txt"} for part in path.relative_to(SITE).parts):
            raise RuntimeError(f"Unexpected private-scope path: {path}")
    print("Validated rendered page paths; exported plain-text entry and documents.")

if __name__ == "__main__":
    if sys.argv[1:] == ["prepare"]:
        prepare()
    elif sys.argv[1:] == ["export"]:
        export()
    else:
        raise SystemExit("Usage: python tools/build_pages.py prepare|export")
