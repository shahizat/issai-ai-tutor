from engine import *
LESSON, TITLE, COURSES = "diffusion", "Diffusion models: learning to remove noise", "CSCI 496"
rng = np.random.default_rng(1); N = 300; th = np.linspace(.6, 3.6 * np.pi, N); D = np.c_[th * np.cos(th), th * np.sin(th)] / 11.3 * 1.55; D -= D.mean(0); E0 = rng.normal(size=(N, 2))
ab = lambda u: np.cos(u * np.pi / 2 * .985) ** 2
def fwd(u): a = ab(u); return np.sqrt(a) * D + np.sqrt(1 - a) * E0
def x0hat(x, a): d = ((x[:, None] - np.sqrt(a) * D[None]) ** 2).sum(-1) / (2 * max(1 - a, 1e-5)); w = np.exp(-(d - d.min(1, keepdims=True))); w /= w.sum(1, keepdims=True); return w @ D
T = 60; US = np.linspace(1, 0.0, T + 1); R = [rng.normal(size=(N, 2))]; HAT = []
for i in range(T):
    a, b = ab(US[i]), ab(US[i + 1]); h = x0hat(R[-1], a); HAT.append(h); e = (R[-1] - np.sqrt(a) * h) / np.sqrt(1 - a); R.append(np.sqrt(b) * h + np.sqrt(1 - b) * e)
def cloud(s, Z, x=1, y=1.7, w=6.0, col=BLUE, a=1, sz=40): P = Plot(s, x, y, w, w * .95, (-3, 3), (-3, 3)); s.box(x, y, w, w * .95, PANEL, a=a); ok = (abs(Z) < 2.95).all(1); P.dot(Z[ok, 0], Z[ok, 1], color=col, s=sz, a=.9 * a); return P
def b1(s, p):
    u = ramp(p, .25, .7); cloud(s, fwd(u)); s.text(11.7, 6.3, "Add a little noise,\nagain and again.", 29, INK, ramp(p, .15, .3)); s.text(11.7, 4.6, f"noise level  {100 * u:.0f}%", 27, YEL)
    s.note("Going this way is easy. How could a network learn to go back?", ramp(p, .75, .9), YEL)
def b2(s, p):
    s.text(8, 6.5, r"$x_t=\sqrt{\bar\alpha_t}\;x_0+\sqrt{1-\bar\alpha_t}\;\varepsilon$", 44, INK, ramp(p, 0, .12))
    for i, (h, t, c) in enumerate([("1", "take real data\nand add known noise", BLUE), ("2", "ask the network:\nwhat noise was added?", YEL), ("3", "compare its guess with\nthe noise we used", GRN)]):
        a = ramp(p, .2 + i * .2, .32 + i * .2); s.box(.9 + i * 4.9, 2.5, 4.5, 2.5, PANEL, c, a); s.text(3.15 + i * 4.9, 4.45, h, 28, c, a); s.text(3.15 + i * 4.9, 3.4, t, 22, INK, a)
    s.note("We made the noise ourselves, so we always have the right answer.", ramp(p, .8, .92))
def b3(s, p):
    k = int(T * ramp(p, .1, .85)); cloud(s, R[k], col=GRN); s.text(11.7, 6.0, f"step {k} of {T}", 32, INK); s.text(11.7, 4.4, "start from pure noise,\nremove a little each step", 26, MUTE); s.note("This demo uses an exact denoiser for these points, not a trained network.", ramp(p, .5, .65), MUTE, size=22)
def b4(s, p):
    for i, (k, t) in enumerate([(3, "very noisy"), (30, "half way"), (48, "nearly clean")]):
        a = ramp(p, .05 + i * .1, .15 + i * .1); cloud(s, R[k], .7 + i * 5.1, 2.3, 4.4, MUTE, a, 16); P = Plot(s, .7 + i * 5.1, 2.3, 4.4, 4.18, (-3, 3), (-3, 3)); h = HAT[k]; P.dot(h[:, 0], h[:, 1], color=YEL, s=20, a=ramp(p, .45, .6)); s.text(2.9 + i * 5.1, 7.1, t, 25, INK, a)
    s.note("Yellow: the best guess of the clean data, made from that step.", ramp(p, .5, .65), YEL)
def b5(s, p):
    cloud(s, R[0], .9, 2.2, 5.0, MUTE, 1, 22); s.arrow(6.3, 4.6, 9.5, 4.6, YEL, ramp(p, .2, .35), 6); s.text(7.9, 5.2, "one jump", 26, YEL, ramp(p, .2, .35)); s.box(9.9, 2.2, 5.0, 4.75, PANEL, YEL); s.text(12.4, 4.6, "?", 90, YEL, ramp(p, .3, .45))
    s.note("Pure noise to clean data in a single step: what would you get?", ramp(p, .55, .7), YEL)
POSTER = 2
BEATS = [
 ("Here is some structured data: points on a spiral. Add a little random noise, again and again, until nothing is left of it. Destroying structure is easy. But how could a network learn to run this backwards?", b1, 4),
 ("Here is the trick. Take real data, and add noise that you generated yourself. Ask the network to guess which noise was added. Because you made the noise, you always know the right answer. Training is ordinary regression.", b2, 0),
 ("To generate, start from pure noise. Estimate the noise, remove a small part of it, and repeat. The structure appears gradually. No single step has to do anything difficult.", b3, 0),
 ("Why so many steps? Look at the best guess at each stage. When the input is very noisy, many clean answers are possible, so the best guess is a blur near the middle. As the noise drops, the guess sharpens.", b4, 0),
 ("Your turn. Suppose we skip the small steps, and jump from pure noise to clean data at once, using that best guess. What would the result look like, and why?", b5, 2)]
