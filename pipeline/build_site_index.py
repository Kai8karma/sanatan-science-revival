"""
Build docs/catalog.json from catalog/topics_100.yaml + reels/*/meta.yaml
Usage: python pipeline/build_site_index.py          # write docs/catalog.json
       python pipeline/build_site_index.py --check  # fail if catalog.json is stale or reel folders drift

- Every reel in topics_100.yaml is included.
- Reels that exist only as reels/<id>-<slug>/meta.yaml (e.g. 101+ "from-reel" drafts)
  are appended; their meta.yaml must carry hooks: {en, hi-latn, hi}.
- A reel folder whose id/slug disagrees with the catalog is an error.
"""
import json, pathlib, sys, yaml
ROOT = pathlib.Path(__file__).resolve().parents[1]
LANGS = ("en", "hi-latn", "hi")


def build():
    data = yaml.safe_load((ROOT/"catalog"/"topics_100.yaml").read_text(encoding="utf-8"))
    items, errors = {}, []
    for pillar in data["pillars"]:
        for r in pillar["reels"]:
            items[r["id"]] = {
                "id": r["id"], "slug": r["slug"], "pillar": r["pillar"],
                "epistemic_tag": r["epistemic_tag"], "claim": r["claim_summary"],
                "hooks": r["hooks"], "verification": r["verification"], "status": r["status"]
            }
    for meta_path in sorted((ROOT/"reels").glob("*/meta.yaml")):
        m = yaml.safe_load(meta_path.read_text(encoding="utf-8"))
        folder = meta_path.parent.name
        if folder != f"{m['id']}-{m['slug']}":
            errors.append(f"{folder}: folder name does not match meta id/slug {m['id']}-{m['slug']}")
        if m["id"] in items:
            if items[m["id"]]["slug"] != m["slug"]:
                errors.append(f"{folder}: catalog has id {m['id']} = '{items[m['id']]['slug']}'")
            continue
        hooks = m.get("hooks") or {}
        missing = [l for l in LANGS if l not in hooks]
        if missing:
            errors.append(f"{folder}: not in catalog and meta.yaml lacks hooks {missing}")
            continue
        items[m["id"]] = {
            "id": m["id"], "slug": m["slug"], "pillar": m["pillar"],
            "epistemic_tag": m["epistemic_tag"], "claim": m["claim_summary"],
            "hooks": {l: hooks[l] for l in LANGS}, "verification": m["verification"], "status": m["status"]
        }
    reels = [items[k] for k in sorted(items)]
    return json.dumps({"count": len(reels), "reels": reels}, ensure_ascii=False, indent=2), errors


def main():
    text, errors = build()
    for e in errors:
        print("ERROR:", e)
    out = ROOT/"docs"/"catalog.json"
    if "--check" in sys.argv:
        stale = not out.exists() or out.read_text(encoding="utf-8") != text
        if stale:
            print("ERROR: docs/catalog.json is stale — run: python pipeline/build_site_index.py")
        sys.exit(1 if errors or stale else 0)
    if errors:
        sys.exit(1)
    out.parent.mkdir(exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(f"Built catalog.json with {json.loads(text)['count']} reels")


if __name__ == "__main__":
    main()
