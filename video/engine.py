"""Small lesson-video engine: matplotlib frames + Kokoro speech + ffmpeg.

Everything runs on a CPU, offline once the voice model is downloaded.
A scene module defines LESSON (id), TITLE, COURSES and BEATS. Each beat is
(narration, draw_function, think_seconds). draw_function(s, p) draws one frame;
p runs from 0 to 1 while the narration plays and stays at 1 during think time.
"""
import hashlib, os, subprocess, sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle, Wedge

BG, INK, MUTE = "#0E1526", "#EEF2F8", "#9AA8BE"
BLUE, YEL, RED, GRN, PUR = "#5AB0FF", "#FFC857", "#FF7676", "#5DD39E", "#BFA0FF"
PANEL = "#1A2540"
W, H, FPS, SR = 1920, 1080, 24, 24000
plt.rcParams.update({"font.family": ["Lato", "DejaVu Sans"], "mathtext.fontset": "cm"})


def ramp(p, a=0.0, b=1.0):
    """Eased 0..1 as p goes from a to b."""
    x = min(1.0, max(0.0, (p - a) / max(1e-9, b - a)))
    return x * x * (3 - 2 * x)


class Scene:
    """Canvas with a fixed 16 x 9 coordinate system."""

    def __init__(self, title, courses):
        self.fig = plt.figure(figsize=(16, 9), dpi=W / 16, facecolor=BG)
        self.ax = self.fig.add_axes([0, 0, 1, 1])
        self.title, self.courses = title, courses

    def begin(self):
        self.ax.clear()
        self.ax.set_xlim(0, 16); self.ax.set_ylim(0, 9); self.ax.axis("off")
        self.text(0.7, 8.35, self.title, 25, INK, ha="left", weight="bold")
        self.text(15.3, 8.35, self.courses, 16, MUTE, ha="right")

    def text(self, x, y, t, size=24, color=INK, a=1, ha="center", va="center", weight="normal", mono=False, rot=0):
        if a <= 0: return
        kw = {"family": "DejaVu Sans Mono"} if mono else {}
        self.ax.text(x, y, t, fontsize=size, color=color, alpha=a, ha=ha, va=va, weight=weight,
                     rotation=rot, linespacing=1.45, zorder=6, **kw)

    def box(self, x, y, w, h, fc=PANEL, ec=None, a=1, lw=2, r=0.12, z=2):
        if a <= 0: return
        self.ax.add_patch(FancyBboxPatch((x + r, y + r), w - 2 * r, h - 2 * r, boxstyle=f"round,pad={r}",
                                         fc=fc, ec=ec or fc, lw=lw, alpha=a, zorder=z))

    def rect(self, x, y, w, h, fc, a=1, ec="none", lw=1, z=3):
        if a <= 0: return
        self.ax.add_patch(plt.Rectangle((x, y), w, h, fc=fc, ec=ec, lw=lw, alpha=a, zorder=z))

    def arrow(self, x0, y0, x1, y1, color=INK, a=1, lw=3, rad=0, z=5, ms=22):
        if a <= 0 or np.hypot(x1 - x0, y1 - y0) < 0.03: return
        self.ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle="-|>", mutation_scale=ms, color=color,
                                          lw=lw, alpha=a, shrinkA=0, shrinkB=0, zorder=z,
                                          connectionstyle=f"arc3,rad={rad}"))

    def line(self, xs, ys, color=INK, lw=3, a=1, ls="-", z=4):
        if a > 0: self.ax.plot(xs, ys, color=color, lw=lw, alpha=a, ls=ls, zorder=z, solid_capstyle="round")

    def dot(self, x, y, color=YEL, s=180, a=1, z=7, ec="none"):
        if a > 0: self.ax.scatter(np.atleast_1d(x), np.atleast_1d(y), s=s, color=color, alpha=a, zorder=z, edgecolors=ec)

    def note(self, t, a=1, color=INK, y=0.85, size=25):
        """One-line takeaway along the bottom."""
        self.text(8, y, t, size, color, a)

    def think(self, frac):
        self.rect(11.2, 8.0, 4.2, 0.75, BG, z=8)
        self.box(12.15, 7.97, 3.15, 0.76, fc=YEL, z=8)
        self.ax.text(12.45, 8.34, "Pause and predict", fontsize=17, color=BG, weight="bold", va="center", zorder=9)
        self.ax.add_patch(Wedge((14.9, 8.35), 0.22, 90 - 360 * (1 - frac), 90, color=BG, zorder=9))

    def frame(self):
        self.fig.canvas.draw()
        return bytes(self.fig.canvas.buffer_rgba())


class Plot:
    """Data coordinates drawn inside a rectangle of the scene."""

    def __init__(self, s, x, y, w, h, xlim, ylim):
        self.s, self.r, self.xl, self.yl = s, (x, y, w, h), xlim, ylim

    def X(self, v): return self.r[0] + (np.asarray(v, float) - self.xl[0]) / (self.xl[1] - self.xl[0]) * self.r[2]
    def Y(self, v): return self.r[1] + (np.asarray(v, float) - self.yl[0]) / (self.yl[1] - self.yl[0]) * self.r[3]

    def axes(self, xlabel="", ylabel="", x0=None, y0=None):
        x0 = self.xl[0] if x0 is None else x0; y0 = self.yl[0] if y0 is None else y0
        x, y, w, h = self.r
        self.s.line([x, x + w], [self.Y(y0)] * 2, MUTE, 2); self.s.line([self.X(x0)] * 2, [y, y + h], MUTE, 2)
        if xlabel: self.s.text(x + w, float(self.Y(y0)) - 0.35, xlabel, 19, MUTE, ha="right")
        if ylabel: self.s.text(float(self.X(x0)) + 0.15, y + h + 0.1, ylabel, 19, MUTE, ha="left")

    def curve(self, xs, ys, color=BLUE, lw=4, a=1, ls="-"):
        ys = np.asarray(ys, float).copy(); xs = np.asarray(xs, float)
        ys[(ys < self.yl[0]) | (ys > self.yl[1])] = np.nan
        self.s.line(self.X(xs), self.Y(ys), color, lw, a, ls)

    def dot(self, x, y, **k): self.s.dot(self.X(x), self.Y(y), **k)
    def arrow(self, x0, y0, x1, y1, **k): self.s.arrow(float(self.X(x0)), float(self.Y(y0)), float(self.X(x1)), float(self.Y(y1)), **k)
    def text(self, x, y, t, *args, **k): self.s.text(float(self.X(x)), float(self.Y(y)), t, *args, **k)


# ---------------------------------------------------------------- speech
_voice = None
def speak(text, voice="af_heart"):
    global _voice
    models = os.environ.get("KOKORO_DIR", os.path.expanduser("~/models"))
    cache = os.path.join(os.path.dirname(__file__), ".cache"); os.makedirs(cache, exist_ok=True)
    path = os.path.join(cache, hashlib.sha1((voice + text).encode()).hexdigest() + ".npy")
    if os.path.exists(path): return np.load(path)
    if _voice is None:
        from kokoro_onnx import Kokoro
        _voice = Kokoro(f"{models}/kokoro-v1.0.int8.onnx", f"{models}/voices-v1.0.bin")
    audio, _ = _voice.create(text, voice=voice, speed=0.96, lang="en-us")
    np.save(path, audio.astype(np.float32)); return audio


def stamp(t): return f"{int(t // 3600):02d}:{int(t // 60) % 60:02d}:{t % 60:06.3f}"


def render(mod, outdir):
    """Render one scene module to outdir/video.mp4, poster.png and captions.vtt."""
    os.makedirs(outdir, exist_ok=True)
    s = Scene(mod.TITLE, mod.COURSES)
    audio, plan, vtt, t = [], [], ["WEBVTT", ""], 0.0
    for text, fn, think in mod.BEATS:
        spoken = getattr(mod, "SAY", {})
        say = text
        for k, v in spoken.items(): say = say.replace(k, v)
        a = speak(say); n = int(np.ceil((len(a) / SR + 0.45) * FPS)); k = int(think * FPS)
        audio.append(np.concatenate([a, np.zeros(int((n + k) / FPS * SR) - len(a), np.float32)]))
        parts = [x.strip() for x in text.replace("? ", "?|").replace(". ", ".|").replace(": ", ":|").split("|")]
        total, at = sum(map(len, parts)), t
        for x in parts:
            d = len(x) / total * len(a) / SR; vtt += [f"{stamp(at)} --> {stamp(at + d)}", x, ""]; at += d
        plan.append((fn, n, k)); t += (n + k) / FPS
    open(f"{outdir}/captions.vtt", "w").write("\n".join(vtt))
    import soundfile as sf
    wav = f"{outdir}/.a.wav"; sf.write(wav, np.concatenate(audio), SR)
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}",
        "-r", str(FPS), "-i", "-", "-i", wav, "-i", f"{outdir}/captions.vtt", "-map", "0:v", "-map", "1:a", "-map", "2:s",
        "-c:v", "libx264", "-preset", "medium", "-crf", "23", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "96k",
        "-af", "loudnorm=I=-16:TP=-1.5", "-ar", "48000", "-c:s", "mov_text", "-metadata:s:s:0", "language=eng",
        "-movflags", "+faststart", f"{outdir}/video.mp4"], stdin=subprocess.PIPE)
    poster_at = getattr(mod, "POSTER", 0)
    for i, (fn, n, k) in enumerate(plan):
        done = False
        for f in range(n + k):
            p = min(1.0, f / (n * 0.92))
            if p < 1.0 or not done or (k and f >= n):
                s.begin(); fn(s, p)
                if k and f >= n: s.think(1 - (f - n) / k)
                buf = s.frame(); done = p >= 1.0
            ff.stdin.write(buf)
        if i == poster_at: s.begin(); fn(s, 1.0); s.fig.savefig(f"{outdir}/poster.png", dpi=80, facecolor=BG)
    ff.stdin.close(); assert ff.wait() == 0; os.remove(wav); plt.close(s.fig)
    return t


def stills(mod, path):
    """Contact sheet of the end of every beat, for a fast visual check."""
    from PIL import Image
    ims = []
    for _, fn, think in mod.BEATS:
        for p in (0.5, 1.0):
            s = Scene(mod.TITLE, mod.COURSES); s.begin(); fn(s, p)
            if think and p == 1.0: s.think(0.6)
            s.frame(); ims.append(Image.fromarray(np.asarray(s.fig.canvas.buffer_rgba())).convert("RGB").resize((960, 540))); plt.close(s.fig)
    sheet = Image.new("RGB", (1920, 540 * (len(ims) // 2)))
    for i, im in enumerate(ims): sheet.paste(im, (960 * (i % 2), 540 * (i // 2)))
    sheet.save(path)
