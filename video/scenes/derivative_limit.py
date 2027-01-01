from engine import *
LESSON, TITLE, COURSES = "derivative-limit", "The derivative as a limit", "MATH 161"
SAY = {"x²": "x squared", "0/0": "zero over zero", "2 + h": "two plus h", "|x|": "absolute value of x"}
f = lambda x: x ** 2
xs = np.linspace(-0.3, 2.3, 200)
def base(s):
    P = Plot(s, 1, 1.6, 7.6, 5.9, (-0.3, 2.3), (-0.4, 4.6)); P.axes("x", "f(x) = x²", 0, 0); P.curve(xs, f(xs)); return P
def secant(s, P, h, a=1):
    m = 2 + h; t = np.linspace(0.45, 2.25, 60); P.curve(t, 1 + m * (t - 1), YEL, 4, a)
    P.dot(1, 1, color=INK, s=200, a=a); P.dot(1 + h, f(1 + h), color=RED, s=200, a=a)
rows = [(1, "3"), (0.5, "2.5"), (0.1, "2.1"), (0.01, "2.01")]
def table(s, k):
    s.text(11, 7.0, "gap h", 23, MUTE); s.text(13.7, 7.0, "slope", 23, MUTE)
    for i, (h, m) in enumerate(rows):
        a = ramp(k, i, i + 0.6); s.text(11, 6.1 - i * 0.85, f"{h}", 28, INK, a); s.text(13.7, 6.1 - i * 0.85, m, 28, YEL, a)
def b1(s, p):
    P = base(s); secant(s, P, 1, ramp(p, .25, .45)); table(s, ramp(p, .5, .6) * 1.0)
    s.note("A line through two points has slope 3. Now slide the red point closer.", ramp(p, .6, .75))
def b2(s, p):
    P = base(s); h = 1 - 0.9 * ramp(p, 0, .75); secant(s, P, h); table(s, 1 + 2 * ramp(p, .2, .8))
    s.note("Where is the slope heading?", ramp(p, .8, .95), YEL)
def b3(s, p):
    P = base(s); secant(s, P, 0.1); table(s, 4)
    s.text(12.3, 2.4, r"$\frac{f(1+0)-f(1)}{0}=\frac{0}{0}$", 36, RED, ramp(p, .35, .55))
    s.note("Setting h = 0 gives no slope at all.", ramp(p, .6, .75), RED)
def b4(s, p):
    s.text(8, 6.3, r"$\frac{(1+h)^2-1}{h}$", 46, INK, ramp(p, 0, .12))
    s.text(8, 4.6, r"$=\ \frac{2h+h^2}{h}$", 46, INK, ramp(p, .22, .36))
    s.text(8, 2.9, r"$=\ 2+h\ \ \longrightarrow\ \ 2$", 46, YEL, ramp(p, .48, .62))
    s.note("The derivative is the value approached, not the value at h = 0.", ramp(p, .75, .88))
def b5(s, p):
    P = Plot(s, 3.5, 2.0, 9, 5.2, (-2, 2), (-0.3, 2)); P.axes("x", "", -2, 0); t = np.array([-2, 0, 2.]); P.curve(t, abs(t)); P.text(1.15, 1.75, "f(x) = |x|", 25, BLUE)
    P.dot(0, 0, color=INK, s=220); d = 1.6 - 1.2 * ramp(p, .2, .8); P.dot(-d, d, color=RED); P.dot(d, d, color=YEL)
    s.note("What slope does each side approach at 0? Take your answer to the tutor.", ramp(p, .5, .65), YEL)
BEATS = [
 ("Here is the curve x². Take two points on it: one at x equals one, and one a gap h further along. With a gap of one, the line between them has slope three.", b1, 0),
 ("Now shrink the gap. Half gives two point five. One tenth gives two point one. Before we go on: what number is the slope heading toward?", b2, 4),
 ("It is tempting to just set the gap to zero. But then both points are the same point, and the formula says 0/0. That is not a slope.", b3, 0),
 ("So simplify first, while h is not zero. The top becomes two h plus h squared. Divide by h, and you get 2 + h. As h shrinks, that gets as close to two as you like. That limit is the derivative.", b4, 0),
 ("Your turn. Look at |x|, at zero. Slide in from the left, then from the right. Do the two slopes agree? And what does that tell you about the derivative there?", b5, 2)]
