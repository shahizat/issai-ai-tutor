from engine import *
LESSON, TITLE, COURSES = "convolution", "Convolution: one small detector, everywhere", "CSCI 494 · SCAI 305"
I = np.zeros((7, 7), int); I[:, 4:] = 1; K = np.array([[-1, 0, 1]] * 3); O = np.array([[int((I[r:r + 3, c:c + 3] * K).sum()) for c in range(5)] for r in range(5)])
def mat(s, M, x, top, q, shade, size=20, upto=None, label=""):
    for r in range(M.shape[0]):
        for c in range(M.shape[1]):
            on = upto is None or r * M.shape[1] + c < upto
            s.rect(x + c * q, top - (r + 1) * q, q * .94, q * .94, shade(M[r, c]) if on else "#172038"); 
            if on: v = M[r, c]; s.ax.text(x + (c + .47) * q, top - (r + .53) * q, str(v).replace("-", "–"), fontsize=size, color=BG if shade(v) in (INK, YEL, GRN, RED) else INK, ha="center", va="center", zorder=5)
    if label: s.text(x + M.shape[1] * q / 2, top + .35, label, 21, MUTE)
img = lambda v: INK if v else "#2B3A5E"
ker = lambda v: {1: GRN, 0: "#2B3A5E", -1: RED}[v]
out = lambda v: YEL if v else "#2B3A5E"
def win(s, x, top, q, r, c): s.ax.add_patch(plt.Rectangle((x + c * q, top - (r + 3) * q), 3 * q, 3 * q, fill=False, ec=YEL, lw=5, zorder=6))
def b1(s, p):
    mat(s, I, .9, 6.9, .72, img, label="image: 0 is dark, 1 is bright"); mat(s, K, 7.2, 5.85, .9, ker, 24, label="filter"); win(s, .9, 6.9, .72, 2, 0)
    s.text(13, 5.2, "Multiply the 9 pairs,\nthen add them up.", 26, INK, ramp(p, .35, .5)); s.note("What is the output on the flat dark area? And across the edge?", ramp(p, .7, .85), YEL)
def b2(s, p):
    k = int(round(24 * ramp(p, .08, .85))); r, c = divmod(k, 5); mat(s, I, .9, 6.9, .72, img, label="image"); mat(s, K, 6.75, 5.85, .9, ker, 24, label="filter"); win(s, .9, 6.9, .72, r, c)
    mat(s, O, 10.5, 6.6, .9, out, 24, upto=k + 1, label="output"); s.note(f"Sum at this position: {O[r, c]}", 1, YEL if O[r, c] else INK)
def b3(s, p):
    for i, (M, t, v, c) in enumerate([(np.zeros((3, 3), int), "flat dark", "0", INK), (I[:3, 2:5], "edge", "3", YEL), (np.ones((3, 3), int), "flat bright", "0", INK)]):
        a = ramp(p, .1 + i * .2, .2 + i * .2); x = 1.5 + i * 5
        if a > .3: mat(s, M, x, 6.6, .9, img, 24, label=t)
        s.text(x + 1.35, 3.0, f"output {v}", 30, c, a)
    s.note("The filter ignores brightness. It answers to change, left to right.", ramp(p, .7, .85))
def b4(s, p):
    s.text(4.3, 6.4, "convolution", 29, GRN); s.text(4.3, 4.9, "9", 74, GRN, ramp(p, .1, .25)); s.text(4.3, 3.6, "weights, shared\nby every position", 24, INK, ramp(p, .1, .25))
    s.text(11.7, 6.4, "fully connected", 29, RED); s.text(11.7, 4.9, "1225", 74, RED, ramp(p, .35, .5)); s.text(11.7, 3.6, "49 inputs × 25 outputs", 24, INK, ramp(p, .35, .5))
    s.note("Sharing weights also means: shift the edge, and the response shifts with it.", ramp(p, .7, .85))
def b5(s, p):
    mat(s, I.T, 1.2, 6.9, .72, img, label="image, rotated"); mat(s, K, 7.3, 5.85, .9, ker, 24, label="same filter"); s.text(13.1, 4.9, "output = ?", 40, YEL, ramp(p, .3, .45))
    s.note("What does the filter report now? Take your answer to the tutor.", ramp(p, .6, .75), YEL)
BEATS = [
 ("This tiny image is dark on the left and bright on the right. Next to it is a filter with nine weights. Lay it on the image, multiply each pair, and add them up. What will it give on the flat dark area? And what about across the edge?", b1, 4),
 ("Slide it over every position. On the flat dark part, the sum is zero. As soon as the window touches the edge, the sum is three. We have built an edge detector.", b2, 0),
 ("Look at the three cases. Flat dark gives zero. Flat bright also gives zero, because the minus ones cancel the plus ones. Only the change from left to right gives a strong answer. In a trained network, nobody writes these weights. They are learned.", b3, 0),
 ("Why not connect everything to everything? For this image, that takes more than twelve hundred weights. The filter needs nine, because the same nine are reused at every position.", b4, 0),
 ("Your turn. Rotate the image, so the edge is now horizontal, and keep the same filter. What does the output look like? And what would you change in order to detect this edge?", b5, 2)]
