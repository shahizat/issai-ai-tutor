from engine import *
LESSON, TITLE, COURSES = "attention", "Attention: a weighted look at every word", "CSCI 494 · CSCI 393 · CSCI 496"
WD = ["cat", "rug", "hungry"]; SC = np.array([2., 1., 0.]); sm = lambda z: np.exp(z) / np.exp(z).sum(); WT = sm(SC)
SENT = "The  cat  left  the  rug  because  it  was  hungry".split("  "); PX = [1.5, 2.9, 4.3, 5.7, 7.0, 8.9, 10.6, 12.0, 13.9]
def sent(s, w=None, a=1, y=3.3):
    for i, t in enumerate(SENT): s.text(PX[i], y - .12, t, 30, YEL if t == "it" else BLUE if t in WD else INK, va="baseline")
    if w is not None:
        for t, v in zip(WD, w): i = SENT.index(t); d = PX[i] - 10.6; s.arrow(10.6, y + .45, PX[i], y + .5, BLUE, a * (.35 + .65 * v), 2 + 14 * v, rad=.38 if d < 0 else -.38)
def bars(s, v, x, label, col, k=1, top=1.0, fmt="{:.2f}"):
    s.text(x + 1.7, 7.0, label, 24, MUTE)
    for i, (t, u) in enumerate(zip(WD, v)): y = 5.9 - i * 1.15; s.text(x - .3, y - .12, t, 25, INK, ha="right", va="baseline"); s.rect(x, y - .28, .04 + 3.4 * u / top * k, .56, col); s.text(x + .25 + 3.4 * u / top * k, y, fmt.format(u), 23, INK, k, ha="left")
def b1(s, p):
    sent(s); s.note("To represent “it”, which words should the model look at most?", ramp(p, .55, .7), YEL); s.text(8, 6.0, "What does “it” refer to?", 34, INK, ramp(p, .25, .4))
def b2(s, p):
    for i, (h, t, c) in enumerate([("Query", "what “it” is\nlooking for", YEL), ("Key", "what each word\noffers as a match", BLUE), ("Value", "what each word\npasses on", GRN)]):
        a = ramp(p, .08 + i * .2, .2 + i * .2); s.box(1 + i * 4.9, 3.6, 4.2, 3.2, PANEL, c, a); s.text(3.1 + i * 4.9, 6.1, h, 31, c, a); s.text(3.1 + i * 4.9, 4.7, t, 25, INK, a)
    s.note("score = query · key      a large dot product means a good match", ramp(p, .75, .9), size=27)
def b3(s, p):
    bars(s, SC, 2.6, "scores (made up)", BLUE, ramp(p, .05, .2), 2.4, "{:.0f}"); s.arrow(7.3, 4.8, 9.0, 4.8, MUTE, ramp(p, .3, .4)); s.text(8.15, 5.3, "softmax", 24, INK, ramp(p, .3, .4))
    if p > .4: bars(s, WT, 11.0, "weights", YEL, ramp(p, .4, .6))
    s.text(8, 2.1, f"output for “it”  =  {WT[0]:.2f} V(cat) + {WT[1]:.2f} V(rug) + {WT[2]:.2f} V(hungry)", 27, GRN, ramp(p, .7, .85))
def b4(s, p):
    for i, (v, t, c) in enumerate([(np.zeros(3), "equal scores", BLUE), (SC, "scores 2, 1, 0", YEL), (SC * 10, "scores 20, 10, 0", RED)]):
        if ramp(p, i * .22, i * .22 + .1) > .5: bars2(s, sm(v), 1.9 + i * 5.1, t, c)
    s.text(8, 2.3, r"$\mathrm{softmax}\!\left(QK^{T}/\sqrt{d_k}\right)V$", 40, INK, ramp(p, .65, .78)); s.note("Dividing by √d stops large vectors from making this all-or-nothing.", ramp(p, .78, .9))
def bars2(s, v, x, label, col):
    s.text(x + .95, 7.0, label, 24, col)
    for i, (t, u) in enumerate(zip(WD, v)): y = 6.1 - i * .95; s.text(x - .15, y - .1, t, 20, INK, ha="right", va="baseline"); s.rect(x, y - .22, .04 + 1.9 * u, .44, col); s.text(x + .2 + 1.9 * u, y, f"{u:.2f}", 20, INK, ha="left")
def b5(s, p):
    o = [8, 1, 6, 4, 0, 2, 7, 5, 3]; k = ramp(p, .2, .55)
    for i, t in enumerate(SENT): x = PX[i] * (1 - k) + PX[o.index(i)] * k; s.text(x, 5.3 + .9 * np.sin(np.pi * k) * (1 if i % 2 else -1), t, 30, YEL if t == "it" else INK, va="baseline")
    s.text(8, 3.1, "No position information. Words shuffled.\nDoes the output for “it” change?", 29, INK, ramp(p, .55, .7)); s.note("Predict, then take your answer to the tutor.", ramp(p, .75, .9), YEL)
BEATS = [
 ("The cat left the rug because it was hungry. You know what it refers to. A model has to work that out with arithmetic. To represent the word it, which other words should it look at the most?", b1, 4),
 ("Attention gives each word three vectors. The query says what this word is looking for. The key says what a word offers. The value is what it passes on. Compare one query with every key, and the dot product becomes a score.", b2, 0),
 (f"Say the scores are two, one, and zero. These are made-up numbers. Softmax turns them into positive weights that add up to one. The output is the weighted mix of values, so here it is mostly cat.", b3, 0),
 ("Now change the scale. Equal scores give an even average. Multiply the scores by ten, and almost everything goes to one word. Vectors with many entries tend to produce large scores, so the formula divides by the square root of the number of entries.", b4, 0),
 ("Your turn. Remove all position information, and shuffle the sentence. Every word keeps its own vectors. Does the output for it change? And what does that tell you about why transformers need positions?", b5, 2)]
