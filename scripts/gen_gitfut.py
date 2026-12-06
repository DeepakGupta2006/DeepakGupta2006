#!/usr/bin/env python3
"""Fetches your live GitFut card numbers and writes data/gitfut.json.
build.py uses them on the card, so the card in your README follows your real GitFut card.
If GitFut can't be reached or its format changes, this script does nothing and the old numbers stay."""
import json, os, pathlib, sys, urllib.request

LOGIN = os.environ.get("GH_LOGIN") or os.environ.get("GITHUB_REPOSITORY_OWNER") or "DeepakGupta2006"
COUNTRY = os.environ.get("GITFUT_COUNTRY", "in")
OUT = pathlib.Path(__file__).resolve().parent.parent / "data" / "gitfut.json"

def flatten(o, out):
    """Collect the first value for every key (lower-cased) from nested dicts/lists."""
    if isinstance(o, dict):
        for k, v in o.items():
            if not isinstance(v, (dict, list)): out.setdefault(str(k).lower(), v)
        for v in o.values():
            if isinstance(v, (dict, list)): flatten(v, out)
    elif isinstance(o, list):
        for v in o: flatten(v, out)
    return out

ASSETS = pathlib.Path(__file__).resolve().parent.parent / "assets"

def fetch_image():
    """Downloads your live GitFut card picture to assets/gitfut-card.<ext>. build.py then shows it in the README."""
    for url in (f"https://gitfut.com/{LOGIN}.png", f"https://gitfut.com/api/card-image/{LOGIN}"):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "profile-readme"})
            with urllib.request.urlopen(req, timeout=30) as r: raw = r.read()
        except Exception as e:
            print("GitFut image fetch failed:", url, e); continue
        ext = ("png" if raw[:8] == b"\x89PNG\r\n\x1a\n" else "webp" if raw[:4] == b"RIFF" and raw[8:12] == b"WEBP"
               else "jpg" if raw[:3] == b"\xff\xd8\xff" else None)
        if not ext or not (5000 < len(raw) < 3_000_000):
            print("not a usable card image:", url, len(raw)); continue
        for old in ASSETS.glob("gitfut-card.*"): old.unlink()
        (ASSETS / f"gitfut-card.{ext}").write_bytes(raw)
        print("saved card image", ext, len(raw)); return

def main():
    if os.environ.get("GITFUT_IMAGE") == "1": fetch_image()
    data = None
    for url in (f"https://gitfut.com/api/card/{LOGIN}?country={COUNTRY}", f"https://gitfut.com/api/card/{LOGIN}"):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "profile-readme", "Accept": "application/json"})
            with urllib.request.urlopen(req, timeout=30) as r:
                data = json.load(r); break
        except Exception as e:
            print("GitFut fetch failed:", url, e)
    if data is None: print("keeping previous card numbers"); return
    f = flatten(data, {})
    pick = {"overall": f.get("ovr", f.get("overall")), "pos": f.get("position", f.get("pos")),
            "pac": f.get("pac"), "sho": f.get("sho"), "pas": f.get("pas"),
            "dri": f.get("dri"), "def": f.get("def"), "phy": f.get("phy")}
    nums = [pick[k] for k in ("overall", "pac", "sho", "pas", "dri", "def", "phy")]
    if not all(isinstance(n, (int, float)) and 1 <= n <= 99 for n in nums):
        print("unexpected GitFut format, keeping previous card numbers:", pick); return
    pick = {k: (int(v) if isinstance(v, (int, float)) else v) for k, v in pick.items() if v not in (None, "")}
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(json.dumps(pick, indent=2), encoding="utf-8")
    print("wrote", OUT, pick)

if __name__ == "__main__":
    main()
