"""Render the short narrated topic videos from content/*.txt into videos/ (upload them to GitHub Releases).

Usage: python video/topics.py [id or course ...] [--part 1/2] [--still out.png]
"""
import importlib, os, pathlib, re, subprocess, sys, tempfile, textwrap
ROOT = pathlib.Path(__file__).resolve().parents[1]; sys.path[:0] = [str(ROOT / "tools"), str(ROOT / "video")]
import numpy as np, soundfile as sf
import build_topics
from engine import *
from matplotlib.font_manager import FontProperties
from matplotlib.mathtext import MathTextParser
FPS = 20

SAY = [(r"\bu1\b", "u one"), (r"\bu2\b", "u two"), (r"\be1\b", "e one"), (r"\be2\b", "e two"), (r"(\d?)([xy]{1,2})\^2", r"\1 \2 squared"), (r"(\d)xy", r"\1 x y"), (r" - (?=\w)", " minus "), (r"\bO\((.*?)\)", r"O of \1"), (r"==", " equals equals "), (r"<=|≤", " at most "), (r">=|≥", " at least "), (r"(?<=\w) < (?=\w)", " is less than "), (r"(?<=\w) > (?=\w)", " is greater than "), (r" = ", " equals "), (r" [-−–] (?=\d)", " minus "),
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


_mt = MathTextParser("path"); _fp = FontProperties(size=100)
def width(m, size): return _mt.parse(f"${m}$", 72, _fp)[0] * size / 7200 if m else 0


def math_row(s, d, y, size, color, a=1):
    """Draw one display: text in math mode, and matrices written as [1 2 | 3; 4 5 | 6]. * marks an entry."""
    d = d.replace(r"\frac", r"\dfrac"); parts, gap = [x for x in re.split(r"(\[[^\]]*\])", d) if x.strip()], .16
    def plan(size):
        L = []
        for x in parts:
            if x[0] == "[":
                R = [r.split() for r in x[1:-1].split(";")]; W = [max(width(r[j].lstrip("*"), size) for r in R) if R[0][j] != "|" else 0 for j in range(len(R[0]))]
                L.append((R, W, sum(W) + size * .011 * (len(W) - 1) + .36))
            else: x = re.sub(r"\\$", r"\\ ", x.strip()); L.append((x, None, width(x, size)))
        return L, sum(l[2] for l in L) + gap * (len(L) - 1)
    L, tot = plan(size)
    if tot > 14.2: size *= 14.2 / tot; L, tot = plan(size)
    x, rh = 8 - tot / 2, size * .0215
    for R, W, w in L:
        if W is None: s.text(x, y, f"${R}$", size, color, a, ha="left")
        else:
            h = rh * len(R) / 2 + .05
            for bx, k in ((x, 1), (x + w, -1)): s.line([bx + .12 * k, bx, bx, bx + .12 * k], [y + h, y + h, y - h, y - h], color, 2.5, a)
            cx = x + .18
            for j, cw in enumerate(W):
                if R[0][j] == "|": s.line([cx, cx], [y - h + .05, y + h - .05], MUTE, 1.5, a)
                else:
                    for i, r in enumerate(R): s.text(cx + cw / 2, y + rh * ((len(R) - 1) / 2 - i), f"${r[j].lstrip('*')}$", size, YEL if r[j][0] == "*" else color, a)
                cx += cw + size * .011
        x += w + gap


def worked_slides(t):
    def label(s, x, y, color):
        s.text(8, y, build_topics.label(x), 25, color)
    def problem(s): s.text(8, 7.0, "The problem", 22, YEL); para(s, nice(t["Q"]), 4.7, 36, width=50); s.note("Try the first step on paper.", color=MUTE)
    def step(prev, x, n):
        if re.match(r"Row \d|Solve A", x[2]): prev = next(y for y in reversed(t["steps"][:t["steps"].index(x)]) if y[0] == "S" and re.fullmatch(r"\[[^\]]*\]", y[3]))   # read from the last matrix
        def d(s):
            para(s, nice(t["Q"]), 7.35, 19, MUTE, 110)
            if prev: math_row(s, prev[3], 5.75, 25, MUTE, .75); s.arrow(8 - 4.2, 4.5, 8 - 4.2, 3.85, GRN, lw=3)
            label(s, x[2], 4.17, GRN); math_row(s, x[3], 2.45, 33, INK)
        return d
    def think(prev, q):
        def d(s): para(s, nice(t["Q"]), 7.35, 19, MUTE, 110); prev and math_row(s, prev[3], 5.5, 30, INK); s.box(1.5, 1.4, 13, 2.3, PANEL, YEL); para(s, q, 2.55, 29, width=58)
        return d
    def turn(s): s.text(8, 7.0, "Your turn", 22, YEL); para(s, nice(t["N"]), 4.7, 34, width=52); s.note("Take your steps to the tutor.", color=MUTE)
    out, prev, n = [(t["Q"], problem, 3)], None, 0
    for x in t["steps"]:
        if x[0] == "W": out.append((x[1], think(prev, x[1]), 4))
        else: n += 1; out.append((x[1], step(prev, x, n), .8)); prev = x
    return out + [("Your turn. " + t["N"], turn, 2)]


def nice(t): return re.sub(r"\^2", "²", t)


def frame(s, draw, pause=None, p=None):
    s.begin(); draw(s) if p is None else draw(s, p)
    if pause is not None: s.think(pause)
    s.fig.canvas.draw(); return np.asarray(s.fig.canvas.buffer_rgba())[..., :3].copy()


def render(t, out):
    s = Scene(t["T"] if len(t["T"]) < 72 else t["T"][:70] + "…", t["course"]); audio, items, vtt, clock, last = [], [], ["WEBVTT", ""], 0.0, None
    for text, draw, pause in (worked_slides(t) if "steps" in t else slides(t)):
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
    T = [t for t in build_topics.load() + build_topics.load_worked() if not a or t["id"] in a or t["dir"] in a]
    if still:
        from PIL import Image
        R = []
        for t in T:
            if "steps" in t: continue
            s = Scene(t["T"], t["course"]); R.append(np.concatenate([np.asarray(Image.fromarray(frame(s, f)).resize((480, 270))) for _, f, _ in slides(t)], 1)); plt.close(s.fig)
        Image.fromarray(np.concatenate(R)).save(still); sys.exit()
    (ROOT / "videos").mkdir(exist_ok=True)
    for t in T[part[0] - 1::part[1]]:
        out = ROOT / f"videos/{t['dir']}--{t['slug']}.mp4"
        if not out.exists() and len(T) > 1: subprocess.run([sys.executable, __file__, t["id"]], check=True); continue   # a fresh process per video keeps memory low
        if not out.exists(): tmp = out.with_suffix(".part.mp4"); d = render(t, tmp); tmp.rename(out); print(f"{t['id']}: {d:.0f} s", flush=True)
