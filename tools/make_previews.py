"""Make lessons/<id>/preview.gif: the opening question, silent, up to the end of the first pause.

Usage: python tools/make_previews.py [id ...]     (needs ffmpeg and the cached narration from video/render.py)
"""
import importlib, math, pathlib, subprocess, sys
ROOT = pathlib.Path(__file__).resolve().parents[1]; sys.path[:0] = [str(ROOT / "video")]
import engine
for p in sorted(ROOT.glob("lessons/*/video.mp4")):
    i = p.parent.name
    if sys.argv[1:] and i not in sys.argv[1:]: continue
    m = importlib.import_module("scenes." + i.replace("-", "_")); end = 0
    for text, _, think in m.BEATS:
        for k, v in getattr(m, "SAY", {}).items(): text = text.replace(k, v)
        end += math.ceil((len(engine.speak(text)) / engine.SR + 0.45) * engine.FPS) / engine.FPS + think
        if think: break
    out = p.parent / "preview.gif"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-t", f"{end - 0.1:.2f}", "-i", p, "-vf",
        "fps=8,scale=960:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=64:stats_mode=diff[c];[b][c]paletteuse=dither=none:diff_mode=rectangle", out], check=True)
    print(i, f"{end:.1f} s", out.stat().st_size // 1024, "KB", flush=True)
