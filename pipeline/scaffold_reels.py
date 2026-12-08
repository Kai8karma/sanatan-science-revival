"""
Scaffold 100 reel folders from catalog/topics_100.yaml
Usage: python pipeline/scaffold_reels.py
Creates reels/<id>-<slug>/ with meta.yaml, sources.md, verify_*.py stub, scripts/
Idempotent: does not overwrite existing files.
"""
import pathlib, yaml
ROOT = pathlib.Path(__file__).resolve().parents[1]
CATALOG = ROOT / "catalog" / "topics_100.yaml"

TEMPLATE_META = """id: "{id}"
slug: "{slug}"
pillar: "{pillar}"
epistemic_tag: "{tag}"
claim_summary: "{claim}"
verification: "AI-DRAFT"
status: "draft"
duration_sec: 45
languages: ["en", "hi-latn", "hi"]
primary_source: ""
secondary_sources: []
proof_file: "{proof_file}"
sources_file: "sources.md"
"""

TEMPLATE_VERIFY = """"""Verification for {id} {slug} — Status: AI-DRAFT
Tag: {tag} | Claim: {claim}
Run: python {proof_file}
Must print numbers + PASS/FAIL. No network required.
"""
def main():
    # TODO: Replace with real calculation / primary-source check
    print("AI-DRAFT — replace with reproducible calculation")
    print("Claim:", "{claim}")
    print("Tag:", "{tag}")
    print("STATUS: NEEDS SCHOLAR REVIEW")

if __name__ == "__main__":
    main()
"""

def main():
    data = yaml.safe_load((CATALOG).read_text(encoding="utf-8"))
    for pillar in data["pillars"]:
        for reel in pillar["reels"]:
            folder = ROOT / "reels" / f"{reel['id']}-{reel['slug']}"
            folder.mkdir(parents=True, exist_ok=True)
            (folder / "scripts").mkdir(exist_ok=True)
            meta = TEMPLATE_META.format(id=reel["id"], slug=reel["slug"], pillar=reel["pillar"], tag=reel["epistemic_tag"], claim=reel["claim_summary"], proof_file=reel["proof_file"])
            if not (folder / "meta.yaml").exists():
                (folder / "meta.yaml").write_text(meta, encoding="utf-8")
            if not (folder / "sources.md").exists():
                (folder / "sources.md").write_text(f"# Sources — {reel['id']} {reel['slug']}\n\n## Primary\n- [ ] Add primary source with verse/page\n\n## Secondary\n- [ ] Peer-reviewed / scholarly\n\n## What would falsify this claim?\n- \n", encoding="utf-8")
            if not (folder / reel["proof_file"]).exists():
                (folder / reel["proof_file"]).write_text(TEMPLATE_VERIFY.format(id=reel["id"], slug=reel["slug"], tag=reel["epistemic_tag"], claim=reel["claim_summary"], proof_file=reel["proof_file"]), encoding="utf-8")
            for lang in ["en", "hi-latn", "hi"]:
                p = folder / "scripts" / f"{lang}.md"
                if not p.exists():
                    p.write_text(f"# Script {lang} — {reel['slug']}\n\nHook: {reel['hooks'][lang]}\n\n[0-5s] Hook\n[5-35s] Proof / Source\n[35-45s] Tag + CTA: Check link for proof.py\n\nEpistemic Tag: {reel['epistemic_tag']}\n", encoding="utf-8")
    print("Scaffolded 100 reels")

if __name__ == "__main__":
    main()
