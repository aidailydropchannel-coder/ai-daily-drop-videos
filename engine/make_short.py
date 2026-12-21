"""One-stop pipeline for an AI Daily Drop Short.

Folder: videos/<id>/script.json  (see videos/001v2/script.json for the format)
In the script, each scene may have "footage": ["search words", ...] (one entry per clip, 2-3 per scene).

    python3 engine/make_short.py stock  <id>   # writes requests/<id>.json, pushes, waits, downloads clips, makes sheet.jpg
    python3 engine/make_short.py render <id>   # voiceover + full render -> videos/<id>/final.mp4
    python3 engine/make_short.py sheet  <id>   # contact sheet of downloaded clips (build/<id>/sheet.jpg)

Clips land in build/<id>/stock/<scene>_<n>.mp4. To swap a bad clip, edit the scene's "clips" list in
script.json (file names, optional "@start" seconds), or change its "footage" words and run stock again
with a new request id suffix:  python3 engine/make_short.py stock <id> --retry b --only s2_0,s4_1
"""
import json, subprocess, sys, time, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO = "aidailydropchannel-coder/ai-daily-drop-videos"
sys.path.insert(0, str(ROOT / "engine"))


def sh(*cmd, **kw):
    return subprocess.run(cmd, check=True, **kw)


def load(vid):
    return json.load(open(ROOT / "videos" / vid / "script.json"))


def save(vid, spec):
    json.dump(spec, open(ROOT / "videos" / vid / "script.json", "w"), indent=1, ensure_ascii=False)


def build_dir(vid):
    d = ROOT / "build" / vid; (d / "stock").mkdir(parents=True, exist_ok=True); return d


def stock(vid, retry="", only=None):
    spec = load(vid); req_id = vid + (f"-{retry}" if retry else "")
    items = []
    for i, sc in enumerate(spec["scenes"]):
        for n, q in enumerate(sc.get("footage", [])):
            name = f"s{i}_{n}"
            if only and name not in only: continue
            if isinstance(q, dict) and q.get("url"):          # {"url": "https://company.com/press.jpg"}
                items.append({"name": name, "url": q["url"], "q": q.get("q", ""), "kind": "url"})
            else:
                items.append({"name": name, "q": q, "kind": "video"})
    (ROOT / "requests").mkdir(exist_ok=True)
    json.dump({"id": req_id, "items": items}, open(ROOT / "requests" / f"{req_id}.json", "w"), indent=1)
    sh("git", "-C", str(ROOT), "add", "requests", f"videos/{vid}")
    sh("git", "-C", str(ROOT), "commit", "-qm", f"Stock request {req_id}")
    sh("git", "-C", str(ROOT), "push", "-q", "origin", "HEAD:main")
    base = f"https://github.com/{REPO}/releases/download/stock-{req_id}/"
    print("waiting for GitHub Action...", flush=True)
    for _ in range(40):
        time.sleep(15)
        r = subprocess.run(["curl", "-sSL", "-o", "/tmp/manifest.json", "-w", "%{http_code}", base + "manifest.json"],
                           capture_output=True, text=True)
        if r.stdout.strip() == "200": break
    else:
        raise SystemExit("stock release did not appear in 10 min - check the Actions tab on GitHub")
    man = json.load(open("/tmp/manifest.json")); bd = build_dir(vid)
    for m in man:
        if "file" in m:
            sh("curl", "-sSL", "-o", str(bd / "stock" / m["file"]), base + m["file"])
            if m["file"].endswith(".gif"):  # official GIF -> mp4 for the engine (2026-12-21)
                g = bd / "stock" / m["file"]; m["file"] = m["file"][:-4] + ".mp4"
                sh("ffmpeg", "-loglevel", "error", "-y", "-i", str(g), "-pix_fmt", "yuv420p",
                   "-vf", "scale=trunc(iw/2)*2:trunc(ih/2)*2", "-c:v", "libx264", "-crf", "16", str(bd / "stock" / m["file"]))
            print("ok ", m["name"], m["q"], "|", (m.get("tags") or "")[:80])
        else:
            print("ERR", m["name"], m["q"], m.get("error"))
    old = bd / "stock" / "manifest.json"
    merged = (json.load(open(old)) if old.exists() else [])
    merged = [x for x in merged if x["name"] not in {m["name"] for m in man}] + man
    json.dump(merged, open(old, "w"), indent=1)
    # default clip assignment
    have = {m["name"] for m in merged if "file" in m}
    for i, sc in enumerate(spec["scenes"]):
        if sc.get("footage"):
            files = {x["name"]: x["file"] for x in merged if "file" in x}
            sc["clips"] = [(files[f"s{i}_{n}"] + ("" if files[f"s{i}_{n}"].endswith((".jpg", ".jpeg", ".png", ".webp")) else "@1"))
                           for n in range(len(sc["footage"])) if f"s{i}_{n}" in files]
    save(vid, spec)
    sheet(vid)


def sheet(vid):
    from PIL import Image, ImageDraw
    bd = build_dir(vid); ims = []
    for f in sorted((bd / "stock").glob("*.mp4")):
        sh("ffmpeg", "-loglevel", "error", "-y", "-ss", "1.5", "-i", str(f), "-frames:v", "1", "-vf",
           "scale=-2:280", "/tmp/_s.jpg")
        im = Image.open("/tmp/_s.jpg").copy(); ImageDraw.Draw(im).text((6, 6), f.stem, fill="yellow"); ims.append(im)
    if not ims: return
    rows, row, w = [], [], 0
    for im in ims:
        if w + im.width > 2000 and row: rows.append(row); row, w = [], 0
        row.append(im); w += im.width + 6
    rows.append(row)
    S = Image.new("RGB", (2000, 286 * len(rows)), (30, 30, 30))
    for r, rw in enumerate(rows):
        x = 0
        for im in rw: S.paste(im, (x, r * 286)); x += im.width + 6
    S.save(bd / "sheet.jpg", quality=85); print("sheet:", bd / "sheet.jpg")


def lint(spec):
    """Warn about breaks of channel/analysis/latest.md rules before spending time on a render."""
    import re
    warns = []
    scenes = spec.get("scenes", [])
    words = sum(len(re.findall(r"[\w'’]+", sc.get("say", ""))) for sc in scenes)
    # this counter: ~3.0-3.3 words/s at speed 1.15 (012: 69 w = 25.1 s, 016: 76 w = 23.5 s)
    if words > 77: warns.append(f"{words} spoken words (likely over 25 s; aim for 22-25 s)")
    if scenes and scenes[-1].get("type") == "cta":
        n = len(re.findall(r"[\w'’]+", scenes[-1].get("say", "")))
        if n > 12: warns.append(f"CTA line has {n} words (max ~12: question + 'Follow AI Daily Drop')")
    if spec.get("voice") == "bm_george": warns.append("bm_george is not used for Shorts any more (latest.md)")
    for k in ("title", "description"):
        if re.search(r"[<>]", spec.get(k, "")): warns.append(f"'<' or '>' in {k} (YouTube rejects it; use →)")
    if len(spec.get("title", "")) > 60: warns.append("title over 60 characters")
    # 2026-12-05: the only recent Short whose frame 0 showed the real thing (018, AI result image) out-viewed the
    # blurred-stock openers 3-7x. Scene 0 must show the product/result itself.
    if scenes and not any(isinstance(f, dict) and f.get("url") for f in scenes[0].get("footage", [])):
        warns.append("scene 0 has no real image (official product image or AI result as {\"url\": ...}) - stock-only opener")
    # 2026-12-12: frame 0 and frame 1 s were identical in 016-022; scene 0 needs a 2nd clip (cut at hook_cut, 1.0 s)
    if scenes and len(scenes[0].get("clips") or scenes[0].get("footage") or []) < 2:
        warns.append("scene 0 has only 1 clip - add a 2nd (the payoff / product in action) so the picture changes at 1 s")
    if spec.get("accent", "cyan") not in ACCENT_NAMES: warns.append(f"accent '{spec.get('accent')}' unknown (use {ACCENT_NAMES})")
    for w in warns: print("RULE WARNING:", w)
    return warns


ACCENT_NAMES = ["cyan", "yellow", "coral", "lime", "orange"]


def frame0_check(path):
    """Brightness + background detail of frame 0 (scroll-stop test). Calibrated 2026-12-05: blurred stock openers
    (003-019) = mean 50-100, detail 0.6-1.4; 018 (sharp AI image) = 105 / 6.1; 012 (best of late Nov) = 141 / 1.0."""
    import numpy as np
    from PIL import Image, ImageFilter
    sh("ffmpeg", "-loglevel", "error", "-y", "-ss", "0.1", "-i", str(path), "-frames:v", "1", "/tmp/_f0.png")
    im = Image.open("/tmp/_f0.png").convert("L")
    mean = float(np.asarray(im, np.float32).mean())
    detail = float(np.asarray(im.filter(ImageFilter.FIND_EDGES), np.float32)[1450:1850].mean())
    print(f"frame 0: brightness {mean:.0f} (aim 100+), background detail {detail:.1f} (aim 2+)")
    if mean < 85: print("RULE WARNING: frame 0 is dark - use a brighter scene-0 image/clip")
    if detail < 2: print("RULE WARNING: frame 0 background is soft/blurry - show a sharp product/result image")
    # 2026-12-12: does the picture change inside the first second? (mean abs difference, frame 0.1 s vs 1.3 s)
    sh("ffmpeg", "-loglevel", "error", "-y", "-ss", "1.3", "-i", str(path), "-frames:v", "1", "/tmp/_f1.png")
    def small(f): return np.asarray(Image.open(f).convert("L").resize((27, 48), Image.BOX).filter(ImageFilter.GaussianBlur(1)), np.float32)
    change = float(np.abs(small("/tmp/_f0.png") - small("/tmp/_f1.png")).mean())
    # calibrated on 016-022: a real cut = 23-43, push-in/caption only = 4-10, moving product video = 18-22
    print(f"frame 0 -> 1.3 s change: {change:.1f} (aim 20+)")
    if change < 20: print("RULE WARNING: nothing changes in the first second - give scene 0 a 2nd clip (cut at hook_cut 1.0 s)")
    early_dark_check(path)


def early_dark_check(path, until=8.0, step=0.5, limit=60):
    """2026-12-16: 021 (room makeover) cut at ~3 s from a bright result to a dark, grim 'before' photo and the average
    viewer left at 6 s (27% viewed) - the worst Short of the week. Warn on any dark frame in the first 8 s."""
    import numpy as np
    from PIL import Image
    # Calibrated on 018-024: whole-frame brightness is 62-160 for good shots (navy cards ~62, single dips are cuts);
    # 021's grim 'before' photo stayed at 49-58 from 3.0 s to 8 s. Warn only on a dark RUN of 2.5 s or more.
    dark, run, longest = [], 0.0, 0.0
    t = 1.5
    while t <= until + 1e-6:
        sh("ffmpeg", "-loglevel", "error", "-y", "-ss", f"{t:.1f}", "-i", str(path), "-frames:v", "1",
           "-vf", "scale=108:192", "/tmp/_fd.png")
        m = float(np.asarray(Image.open("/tmp/_fd.png").convert("L"), np.float32).mean())
        if m < limit:
            dark.append(f"{t:.1f}s={m:.0f}"); run += step; longest = max(longest, run)
        else:
            run = 0.0
        t += step
    print("first 8 s dark frames (brightness < %d):" % limit, ", ".join(dark) or "none")
    if longest >= 2.5:
        print(f"RULE WARNING: a dark shot lasts {longest:.1f} s in the first 8 s - viewers leave there (021); swap for a bright clip")


def render(vid):
    import os
    spec = load(vid); bd = build_dir(vid)
    lint(spec)
    os.environ["AIDD_ACCENT"] = spec.get("accent", "cyan")   # must be set before render/thumbnail are imported
    import voice as V, numpy as np
    from render import render as do_render
    v = V.Voice()
    for i, sc in enumerate(spec["scenes"]):
        a = V.speak_natural(v, sc["say"], spec["voice"], spec.get("speed", 1.15), seed=i)
        idx = np.where(np.abs(a) > 0.01)[0]; a = a[max(idx[0] - 240, 0): idx[-1] + 2400]
        V.save_wav(bd / f"vo_{i}.wav", a)
    if V.MISSING: print("WARNING spelled-out words (add to CUSTOM in voice.py):", sorted(V.MISSING))
    out = ROOT / "videos" / vid / "final.mp4"
    do_render(str(ROOT / "videos" / vid / "script.json"), str(bd), str(ROOT / "music"), str(out),
              stock_dir=str(bd / "stock"))
    for t in (0.5, 6, 14, 22, 30):
        sh("ffmpeg", "-loglevel", "error", "-y", "-ss", str(t), "-i", str(out), "-frames:v", "1", "-vf", "scale=360:-2",
           str(bd / f"check_{t}.jpg"))
    print("check frames:", bd)
    frame0_check(out)
    from thumbnail import make as make_thumb
    make_thumb(vid)


if __name__ == "__main__":
    cmd, vid = sys.argv[1], sys.argv[2]
    if cmd == "stock":
        retry = sys.argv[sys.argv.index("--retry") + 1] if "--retry" in sys.argv else ""
        only = set(sys.argv[sys.argv.index("--only") + 1].split(",")) if "--only" in sys.argv else None
        stock(vid, retry, only)
    elif cmd == "render": render(vid)
    elif cmd == "sheet": sheet(vid)
    elif cmd == "lint": lint(load(vid))
    elif cmd == "frame0": frame0_check(ROOT / "videos" / vid / "final.mp4")
