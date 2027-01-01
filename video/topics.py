"""Render the short narrated topic videos from content/*.txt into videos/ (upload them to GitHub Releases).

Usage: python video/topics.py [id or course ...] [--part 1/2] [--still out.png]
"""
import importlib, os, pathlib, re, subprocess, sys, tempfile, textwrap
ROOT = pathlib.Path(__file__).resolve().parents[1]; sys.path[:0] = [str(ROOT / "tools"), str(ROOT / "video")]
import numpy as np, soundfile as sf
import build_topics
from engine import *
FPS = 20

SAY = [(r"\bO\((.*?)\)", r"O of \1"), (r"==", " equals equals "), (r"<=|≤", " at most "), (r">=|≥", " at least "), (r"(?<=\w) < (?=\w)", " is less than "), (r"(?<=\w) > (?=\w)", " is greater than "), (r" = ", " equals "), (r" [-−–] (?=\d)", " minus "),
       (r"(?<![\w])[-−–](?=\d)", "minus "), (r"\*(?=[a-z])", "star "), (r" × |(?<=\d)\*(?=\d)| \* ", " times "), (r" / (?=\w)", " divided by "), (r" \+ ", " plus "), (r"\bC\+\+", "C plus plus"), (r"²", " squared"), (r"\^(\w+)", r" to the power \1"), (r"%", " percent"), (r"[\[\]{}|]", " "), (r"_", " ")]


def spoken(t):
    for a, b in SAY: t = re.sub(a, b, t)
    return re.sub(r"\s+", " ", t)


def wrap(t, width):
    """Wrap into lines of similar length, so that no single word is left over."""
    t = re.sub(r"\([^()]{1,12}\)", lambda m: m[0].replace(" ", "\u00a0"), t); t = re.sub(r" ([=+]) ", "\u00a0\\1\u00a0", t)   # keep (3, 2) and y = x in one piece
    n = len(textwrap.wrap(t, width))
    while width > 12 and len(textwrap.wrap(t, width - 1)) == n: width -= 1
    return "\n".join(textwrap.wrap(t, width))


def para(s, t, y, size=30, color=INK, width=60, x=8, ha="center", va="center"):
    s.text(x, y, wrap(t, width).replace("$", r"\$"), size, color, ha=ha, va=va)


def visual(s, v, y=3.0):
    kind, v = v.split(": ", 1)
    if kind == "flow":
        P = [x.strip() for x in v.split(" > ")]; n = len(P); w = min(4.2, (14.6 - .6 * (n - 1)) / n); x0 = 8 - (n * w + .6 * (n - 1)) / 2
        sz = min(26, min(w * 118 / max(map(len, textwrap.wrap(p, 13))) for p in P))
        for i, p in enumerate(P):
            x = x0 + i * (w + .6); s.box(x, y - .85, w, 1.7, PANEL, [BLUE, YEL, GRN, PUR, RED][i % 5]); s.text(x + w / 2, y, "\n".join(textwrap.wrap(p, 13)).replace("$", r"\$"), sz)
            if i: s.arrow(x - .56, y, x - .04, y, MUTE, lw=3)
    elif kind == "pair":
        for i, p in enumerate(v.split(" | ")): s.box(1.2 + i * 7, y - .95, 6.6, 1.9, PANEL, [BLUE, YEL][i]); s.text(4.5 + i * 7, y, "\n".join(textwrap.wrap(p.strip(), 27)).replace("$", r"\$"), 27)
    elif kind == "code":
        L = v.split(" ;; "); h = .55 * len(L) + .5; w = max(9, max(map(len, L)) * .235 + 1); s.box(8 - w / 2, y - h / 2, w, h)
        for i, l in enumerate(L): s.text(8 - w / 2 + .5, y + h / 2 - .52 - .55 * i, l.replace("$", r"\$"), 21, YEL if i == 0 else INK, ha="left", mono=True)
    elif kind == "math": s.text(8, y, f"${v}$", 42, YEL)
    else:
        B = [(a, float(b)) for a, b in (x.strip().rsplit(" ", 1) for x in v.split(","))]; top = max(b for _, b in B); step = min(.85, 2.6 / len(B))
        for i, (a, b) in enumerate(B): yy = y + step * ((len(B) - 1) / 2 - i); s.text(4.9, yy, a, 24, ha="right"); s.rect(5.2, yy - step * .32, max(.05, 7.5 * b / top), step * .64, [BLUE, YEL, GRN, PUR, RED][i % 5]); s.text(5.4 + 7.5 * b / top, yy, f"{b:g}", 23, ha="left")


def figure(t):
    """An animated figure from video/figures/<course>.py, if there is one with the name of the topic."""
    try: m = importlib.import_module("figures." + t["dir"].replace("-", "_"))
    except ModuleNotFoundError: return None
    return getattr(m, t["slug"].replace("-", "_"), None)


def slides(t):
    """[(spoken text, draw function, pause in seconds)]"""
    def q(s): s.text(8, 7.0, "What do you think?", 22, YEL); para(s, t["Q"], 4.7, 36, width=50)
    def h(s): para(s, t["Q"], 6.2, 27, MUTE, 66); s.box(1.5, 2.2, 13, 2.5, PANEL, YEL); s.text(2.1, 4.15, "Hint", 22, YEL, ha="left"); para(s, t["H"], 3.25, 29, width=58)
    def k(s): s.text(1.2, 7.3, "Key idea", 22, GRN, ha="left"); para(s, t["K"], 5.75, 27, width=66); visual(s, t["V"], 2.6)
    fig = figure(t)
    def e(s, p=1):
        s.text(1.2, 7.3, "Example", 22, BLUE, ha="left")
        if fig: para(s, t["E"], 4.6, 28, width=33, x=1.2, ha="left"); fig(s, p)
        else: para(s, t["E"], 4.6, 31, width=58)
    def x(s): s.text(8, 7.0, "Someone says", 22, RED); s.box(1.5, 3.3, 13, 2.8, PANEL, RED); para(s, "“" + t["X"] + "”", 4.7, 32, width=54); s.note("Do you agree?", y=2.2, size=30)
    if fig: e.animated = True
    def n(s): s.text(8, 7.0, "Your turn", 22, YEL); para(s, t["N"], 4.7, 34, width=52); s.note("Take your answer to the tutor.", color=MUTE)
    return [(t["Q"], q, 4), ("Here is a hint. " + t["H"], h, 3), (t["K"], k, .3), ("For example. " + t["E"], e, .3), ("Someone says: " + t["X"] + " Do you agree?", x, 2), ("Your turn. " + t["N"], n, 1.5)]


def frame(s, draw, pause=None, p=None):
    s.begin(); draw(s) if p is None else draw(s, p)
    if pause is not None: s.think(pause)
    s.fig.canvas.draw(); return np.asarray(s.fig.canvas.buffer_rgba())[..., :3].copy()


def render(t, out):
    s = Scene(t["T"] if len(t["T"]) < 52 else t["T"][:50] + "…", t["course"]); audio, items, vtt, clock, last = [], [], ["WEBVTT", ""], 0.0, None
    for text, draw, pause in slides(t):
        a = speak(spoken(text)); dur = round((len(a) / SR + .35) * 10) / 10; img = frame(s, draw)
        if hasattr(draw, "animated"):      # the figure moves while the example is read
            n = round(dur * FPS * .9)
            for j in range(n): items.append(((draw, j / (n - 1)), 1 / FPS))
            items.append((img, dur - n / FPS))
        elif last is not None: items += [(last * (1 - k) + img * k, .1) for k in (.33, .67)]; items.append((img, dur - .2))
        else: items.append((img, dur))
        if pause >= 1: items += [(frame(s, draw, 1 - j / (pause * 2)), .5) for j in range(int(pause * 2))]
        elif pause: items.append((img, pause))
        audio.append(np.concatenate([a, np.zeros(max(0, round((dur + pause) * SR) - len(a)), np.float32)]))
        bits = re.split(r"(?<=[.?!])\s+", text); tot = sum(map(len, bits)); at = clock
        for b in bits: d = len(b) / tot * len(a) / SR; vtt += [f"{stamp(at)} --> {stamp(at + d)}", b, ""]; at += d
        clock += dur + pause; last = img.astype(np.float32)
    name = f"{t['dir']}--{t['slug']}"; (ROOT / "captions").mkdir(exist_ok=True); cap = ROOT / f"captions/{name}.vtt"; cap.write_text("\n".join(vtt), "utf-8")
    with tempfile.TemporaryDirectory() as d:
        sf.write(f"{d}/a.wav", np.concatenate(audio), SR)
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", f"{d}/a.wav", "-i", str(cap), "-map", "0:v", "-map", "1:a", "-map", "2:s",
            "-c:v", "libx264", "-preset", "veryfast", "-tune", "stillimage", "-crf", "24", "-pix_fmt", "yuv420p", "-vf", "scale=1280:720:flags=lanczos", "-c:a", "aac", "-b:a", "80k", "-af", "loudnorm=I=-16:TP=-1.5", "-ar", "48000", "-c:s", "mov_text", "-movflags", "+faststart", str(out)], stdin=subprocess.PIPE)
        for img, dur in items:
            if isinstance(img, tuple): img = frame(s, img[0], p=img[1])
            b = img.astype(np.uint8).tobytes()
            for _ in range(round(dur * FPS)): p.stdin.write(b)
        p.stdin.close(); assert p.wait() == 0
    plt.close(s.fig); return clock


if __name__ == "__main__":
    a = sys.argv[1:]; part, still = (1, 1), None
    if "--part" in a: i = a.index("--part"); part = tuple(map(int, a[i + 1].split("/"))); del a[i:i + 2]
    if "--still" in a: i = a.index("--still"); still = a[i + 1]; del a[i:i + 2]
    T = [t for t in build_topics.load() if not a or t["id"] in a or t["dir"] in a]
    if still:
        from PIL import Image
        R = []
        for t in T:
            s = Scene(t["T"], t["course"]); R.append(np.concatenate([np.asarray(Image.fromarray(frame(s, f)).resize((480, 270))) for _, f, _ in slides(t)], 1)); plt.close(s.fig)
        Image.fromarray(np.concatenate(R)).save(still); sys.exit()
    (ROOT / "videos").mkdir(exist_ok=True)
    for t in T[part[0] - 1::part[1]]:
        out = ROOT / f"videos/{t['dir']}--{t['slug']}.mp4"
        if not out.exists(): tmp = out.with_suffix(".part.mp4"); d = render(t, tmp); tmp.rename(out); print(f"{t['id']}: {d:.0f} s", flush=True)
