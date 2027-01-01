from engine import *
LESSON, TITLE, COURSES = "gradient-descent", "Gradient descent: choosing the step size", "CSCI 494 · CSCI 447"
SAY = {"w²": "w squared"}
t = np.linspace(-3.2, 3.2, 200)
def path(eta, n=8, w=2.0): r = [w]; [r.append(r[-1] * (1 - 2 * eta)) for _ in range(n)]; return np.array(r)
def bowl(s, x=1, y=1.7, w=7.5, h=5.8): P = Plot(s, x, y, w, h, (-3.2, 3.2), (-.5, 10)); P.axes("weight w", "loss = w²", -3.2, 0); P.curve(t, t ** 2); return P
def walk(P, W, k, c=YEL, sz=150):
    for i in range(len(W)):
        a = ramp(k, i - .5, i)
        if i and a > 0: P.arrow(W[i - 1], W[i - 1] ** 2, W[i - 1] + (W[i] - W[i - 1]) * a, W[i - 1] ** 2 + (W[i] ** 2 - W[i - 1] ** 2) * a, color=c, lw=2.5, ms=15)
        if a > .9: P.dot(W[i], W[i] ** 2, color=c, s=sz)
def b1(s, p):
    P = bowl(s); P.dot(2, 4, s=260); g = ramp(p, .3, .45); P.curve([1.2, 2.8], [0.8, 7.2], RED, 4, g)
    s.text(12.2, 6.6, "slope at w is 2w", 28, RED, g); s.text(12.2, 5.2, r"$w \leftarrow w-\eta\cdot 2w$", 38, INK, ramp(p, .5, .65)); s.text(12.2, 4.1, "η is the step size", 24, MUTE, ramp(p, .5, .65))
    s.note("We set η = 1.1. What happens to the loss?", ramp(p, .75, .9), YEL)
def b2(s, p):
    P = bowl(s); W = path(1.1, 2); walk(P, W, 2.2 * ramp(p, .05, .6), RED); k = ramp(p, .1, .6)
    for i, w in enumerate(W): a = ramp(k * 2.4, i, i + .4); s.text(12.2, 6.3 - i * .9, f"w = {w:+.2f}    loss = {w * w:.2f}", 27, RED if i else INK, a)
    s.note("Each step jumps over the minimum and lands higher.", ramp(p, .7, .85), RED)
def b3(s, p):
    s.text(8, 6.4, r"$w_{\mathrm{new}}=w-2\eta w=(1-2\eta)\,w$", 46, INK, ramp(p, 0, .15))
    for i, (e, f, v, c) in enumerate([("0.1", "0.8", "shrinks slowly", BLUE), ("0.5", "0", "lands in one step", GRN), ("0.9", "–0.8", "zigzags, still shrinks", YEL), ("1.1", "–1.2", "grows: diverges", RED)]):
        a = ramp(p, .25 + i * .13, .36 + i * .13); y = 5 - i * .9
        s.text(3.6, y, f"η = {e}", 27, c, a); s.text(7.2, y, f"factor {f}", 27, INK, a); s.text(11.9, y, v, 27, c, a)
    s.note("It converges only if the factor is between –1 and 1.", ramp(p, .84, .95))
def b4(s, p):
    for i, (e, c, name) in enumerate([(.1, BLUE, "η = 0.1"), (.5, GRN, "η = 0.5"), (.9, YEL, "η = 0.9")]):
        P = bowl(s, .8 + i * 5.1, 2.2, 4.3, 4.6); walk(P, path(e, 1 if e == .5 else 7), (1 if e == .5 else 7) * ramp(p, .05, .75), c, 80); s.text(2.95 + i * 5.1, 7.35, name, 26, c)
    s.note("Too small wastes steps. Too large zigzags, or diverges.", ramp(p, .78, .92))
def b5(s, p):
    P = Plot(s, 1, 1.7, 8.4, 5.6, (-3, 3), (-2, 2)); a, b = np.meshgrid(np.linspace(-3, 3, 200), np.linspace(-2, 2, 200)); L = a ** 2 + 10 * b ** 2
    s.ax.contour(P.X(a), P.Y(b), L, levels=[.5, 2, 5, 10, 20, 34], colors=[BLUE], linewidths=2, alpha=.7); s.dot(P.X(0), P.Y(0), GRN)
    w = np.array([2.6, 1.0]); n = int(9 * ramp(p, .2, .8))
    for _ in range(n): q = w - .09 * np.array([2 * w[0], 20 * w[1]]); P.arrow(*w, *q, color=YEL, lw=3, ms=16); w = q
    s.text(12.6, 5.6, r"$L=w_1^2+10\,w_2^2$", 36, INK, ramp(p, .1, .25)); s.text(12.6, 3.9, "Which direction\nlimits the step size?", 26, YEL, ramp(p, .5, .65))
    s.note("Predict, then take your answer to the tutor.", ramp(p, .7, .85), YEL)
BEATS = [
 ("Our loss is w². The slope at any point is two w. Gradient descent takes a step downhill: subtract the slope, times a step size called eta. Suppose we pick eta equal to one point one. What happens to the loss?", b1, 4),
 ("We start at two, where the loss is four. The step is so long that we fly over the minimum and land at minus two point four. The loss went up. The next step is worse. Following the slope downhill made things worse.", b2, 0),
 ("The algebra shows why. Every step multiplies w by one minus two eta. With a small eta, that factor shrinks w slowly. At one half it hits zero at once. At zero point nine it flips sign but still shrinks. At one point one it grows.", b3, 0),
 ("Here are three runs side by side. The small step creeps. The middle one lands immediately, which only happens because this bowl is so simple. The large one zigzags its way in.", b4, 0),
 ("Your turn. Real losses curve more in some directions than in others. Here, one direction is ten times steeper. Which direction limits the step size, and what does that do to progress in the other one?", b5, 2)]
