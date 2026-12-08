"""
Generate EN / Hinglish / Hindi scripts + SRTs from meta.yaml
Usage: python pipeline/generate_scripts.py --reel 001-aryabhata-year
Generates scripts/{en,hi-latn,hi}.srt from .md if missing.
Keeps human-edited scripts intact — only fills missing SRTs.
"""
import argparse, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parents[1]

def md_to_srt(md_path, srt_path):
    text = md_path.read_text(encoding="utf-8")
    lines = [l.strip() for l in text.splitlines() if l.strip() and not l.startswith("#")]
    # Simple 3-chunk SRT for 45s reel
    chunks = [(0,15, lines[0] if lines else "Hook"), (15,35, " ".join(lines[1:3]) if len(lines)>1 else "Proof"), (35,45, "Check link for proof.py — Tag in description")]
    out=[]
    for i,(s,e,t) in enumerate(chunks,1):
        out.append(f"{i}\n00:00:{s:02d},000 --> 00:00:{e:02d},000\n{t[:120]}\n")
    srt_path.write_text("\n".join(out), encoding="utf-8")

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--reel", default=None)
    args=ap.parse_args()
    reels = [ROOT/"reels"/args.reel] if args.reel else sorted((ROOT/"reels").glob("*"))
    for folder in reels:
        for lang in ["en","hi-latn","hi"]:
            md=folder/"scripts"/f"{lang}.md"
            srt=folder/"scripts"/f"{lang}.srt"
            if md.exists() and not srt.exists():
                md_to_srt(md,srt)
    print("SRTs generated")

if __name__=="__main__":
    main()
