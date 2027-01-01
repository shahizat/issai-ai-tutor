from engine import *
LESSON, TITLE, COURSES = "overfitting", "Overfitting: when zero error is bad news", "CSCI 447 · CSCI 494 · SCAI 220"
rng = np.random.default_rng(3); g = lambda x: np.sin(2 * np.pi * x)
X = np.linspace(0, 1, 10); Y = g(X) + rng.normal(0, .22, 10); XT = rng.uniform(0, 1, 200); YT = g(XT) + rng.normal(0, .22, 200); xs = np.linspace(0, 1, 400)
from numpy.polynomial import Polynomial as Po
F = {d: Po.fit(X, Y, d, domain=[0, 1]) for d in range(10)}
rm = lambda d, a, b: float(np.sqrt(np.mean((F[d](a) - b) ** 2)))
TR = [rm(d, X, Y) for d in range(10)]; TE = [rm(d, XT, YT) for d in range(10)]
COL = {1: BLUE, 3: GRN, 9: RED}
def panel(s, i, d, a=1, test=0, size=(4.4, 4.3)):
    P = Plot(s, .7 + i * 5.05, 2.3, *size, (-.03, 1.03), (-1.9, 1.9)); P.axes("", "", -.03, -1.9)
    if test: P.dot(XT[:40], YT[:40], color=MUTE, s=40, a=.8 * test)
    P.curve(xs, F[d](xs), COL[d], 4, a); P.dot(X, Y, color=INK, s=90); s.text(2.9 + i * 5.05, 7.1, f"degree {d}", 26, COL[d]); return P
def b1(s, p):
    for i, d in enumerate((1, 3, 9)): panel(s, i, d, ramp(p, .15 + i * .15, .3 + i * .15))
    s.note("Which curve will do best on new points from the same source?", ramp(p, .75, .9), YEL)
def b2(s, p):
    for i, d in enumerate((1, 3, 9)):
        panel(s, i, d, 1, ramp(p, .3, .45)); s.text(2.9 + i * 5.05, 1.75, f"training error  {TR[d]:.2f}", 21, INK, ramp(p, .05, .2)); s.text(2.9 + i * 5.05, 1.15, f"new-data error  {TE[d]:.2f}", 21, YEL, ramp(p, .5, .65))
def b3(s, p):
    P = Plot(s, 1.5, 1.9, 9, 5.3, (0, 9), (0, .9)); P.axes("model complexity (degree)", "error"); k = max(1, int(1 + 9 * ramp(p, .05, .6))); d = np.arange(10)
    P.curve(d[:k], TR[:k], BLUE, 5); P.curve(d[:k], np.minimum(TE, .9)[:k], YEL, 5)
    s.text(13.2, 5.9, "error on new data", 25, YEL); s.text(13.2, 4.9, "training error", 25, BLUE)
    s.note("Training error keeps falling. Error on new data falls, then rises.", ramp(p, .65, .8))
def b4(s, p):
    for i, (h, t, c) in enumerate([("Underfitting (high bias)", "both errors are high", BLUE), ("Overfitting (high variance)", "small training error, large gap", RED)]):
        a = ramp(p, .05 + i * .28, .2 + i * .28); s.box(1.5, 5.3 - i * 2.1, 13, 1.7, PANEL, c, a); s.text(2, 6.5 - i * 2.1, h, 28, c, a, ha="left"); s.text(2, 5.8 - i * 2.1, t, 25, INK, a, ha="left")
    s.note("Choose the model on validation data. Touch the test set once, at the end.", ramp(p, .68, .82), y=2)
def b5(s, p):
    k = ramp(p, .2, .45); P = Plot(s, 1, 1.8, 8.4, 5.4, (-.03, 1.03), (-1.9, 1.9)); P.axes("", "", -.03, -1.9)
    P.dot(X, Y, color=INK, s=110); P.dot(XT, YT, color=MUTE, s=45, a=k); P.curve(xs, F[9](xs), RED, 4)
    s.text(12.7, 5.6, "10 points  →  200 points", 27, INK, k); s.text(12.7, 4.1, "Refit degree 9.\nWhat happens to\neach error?", 27, YEL, ramp(p, .5, .65)); s.note("Predict, then take your answer to the tutor.", ramp(p, .7, .85), YEL)
BEATS = [
 ("Ten noisy data points, and three models. A straight line. A cubic. And a degree nine polynomial, which passes through every single point. Which one will do best on new data from the same source?", b1, 4),
 (f"On the training points, degree nine is perfect: its error is zero. Now bring in new points. Its error jumps to {TE[9]:.2f}, and the cubic wins with {TE[3]:.2f}. The perfect fit had memorised the noise.", b2, 0),
 ("Plot both errors against complexity. Training error only goes down. Error on new data goes down, and then climbs. So low training error alone tells you nothing about how well a model generalises.", b3, 0),
 ("That gives you a diagnosis. If both errors are high, the model is too simple. If training error is low but the gap is large, it is fitting noise. And always choose using validation data, not the test set.", b4, 0),
 ("Your turn. Keep degree nine, but give it two hundred points instead of ten. What happens to its training error, and what happens to its error on new data?", b5, 2)]
