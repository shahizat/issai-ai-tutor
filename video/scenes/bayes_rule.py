from engine import *
LESSON, TITLE, COURSES = "bayes-rule", "Bayes' rule: why base rates matter", "MATH 321 · CSCI 390"
n = 1000; gx, gy = np.meshgrid(np.arange(50), np.arange(20)); X0 = 0.9 + gx.ravel() * .185; Y0 = 6.9 - gy.ravel() * .255
rng = np.random.default_rng(4); idx = rng.permutation(n); sick = idx[:10]; tp = sick[:9]; fp = idx[10:99]
def dots(s, k_sick=1, k_pos=0, fade=0):
    col = np.array([matplotlib.colors.to_rgb("#50607C")] * n)
    def mix(ix, c, k): col[ix] = col[ix] * (1 - k) + np.array(matplotlib.colors.to_rgb(c)) * k
    mix(sick, RED, k_sick); mix(fp, YEL, k_pos); al = np.ones(n)
    rest = np.setdiff1d(np.arange(n), np.r_[tp, fp]); al[rest] = 1 - .8 * fade
    s.ax.scatter(X0, Y0, s=42, c=np.c_[col, al], zorder=4)
def b1(s, p):
    dots(s, ramp(p, .18, .3)); s.text(13, 6.6, "1000 people", 27); s.text(13, 5.7, "10 are ill (1%)", 27, RED, ramp(p, .18, .3))
    s.text(13, 4.5, "Test catches 90%\nof ill people", 23, INK, ramp(p, .35, .48)); s.text(13, 3.1, "False alarm for 9%\nof healthy people", 23, INK, ramp(p, .5, .62))
    s.note("You test positive. How likely is it that you are ill?", ramp(p, .7, .85), YEL)
def b2(s, p):
    dots(s, 1, ramp(p, .45, .65)); s.text(13, 6.4, "10 ill  →  9 positive", 26, RED, ramp(p, .1, .25)); s.text(13, 5.2, "990 healthy  →\n89 positive", 26, YEL, ramp(p, .45, .65))
    s.note("The false alarms outnumber the real cases.", ramp(p, .75, .9))
def b3(s, p):
    dots(s, 1, 1, ramp(p, 0, .3)); s.text(13, 6.3, "Keep only the\npositives: 98 people", 25, INK, ramp(p, .1, .3))
    s.text(13, 4.3, r"$\frac{9}{9+89}\approx 9\%$", 40, GRN, ramp(p, .5, .65)); s.note("The test raised the chance from 1% to about 9%. It did not make it 90%.", ramp(p, .7, .85))
def b4(s, p):
    s.text(8, 5.9, r"$P(\mathrm{ill}\mid +)=\frac{P(+\mid \mathrm{ill})\,P(\mathrm{ill})}{P(+)}$", 48, INK, ramp(p, 0, .15))
    s.text(8, 3.5, r"$=\frac{0.90\times 0.01}{0.90\times 0.01+0.09\times 0.99}\approx 0.092$", 44, YEL, ramp(p, .3, .45))
    s.note("P(+ | ill) is not P(ill | +).", ramp(p, .65, .8), RED, size=29)
def b5(s, p):
    for i, (t, c, a) in enumerate([("before\n1%", MUTE, 0), ("one positive\n9.2%", YEL, .1), ("second positive\n?", RED, .35)]):
        al = ramp(p, a, a + .15); s.box(1.2 + i * 4.9, 3.4, 3.8, 2.3, PANEL, c, al); s.text(3.1 + i * 4.9, 4.55, t, 28, INK, al)
        if i: s.arrow(.25 + i * 4.9, 4.55, 1.1 + i * 4.9, 4.55, INK, al)
    s.note("An independent second test is also positive. What now? Tell the tutor.", ramp(p, .6, .75), YEL)
BEATS = [
 ("Picture a thousand people. Ten of them are ill. A test catches ninety percent of ill people, but it also gives a false alarm for nine percent of healthy people. You test positive. How likely is it that you are ill?", b1, 5),
 ("Count heads. Of the ten ill people, nine test positive. Of the nine hundred and ninety healthy people, nine percent is about eighty-nine. They test positive too.", b2, 0),
 ("You are somewhere among these ninety-eight positives. Only nine of them are ill. Nine out of ninety-eight is about nine percent. Far below ninety.", b3, 0),
 ("Bayes' rule is that same head count, written as a formula. The common mistake is to swap the two sides. The chance of a positive given illness is not the chance of illness given a positive.", b4, 0),
 ("Your turn. You take a second, independent test, and it is positive again. What is your starting probability this time? Estimate the new answer before you calculate it.", b5, 2)]
