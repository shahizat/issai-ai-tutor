from engine import *
LESSON, TITLE, COURSES = "eigenvectors", "Eigenvectors: directions that survive", "MATH 273"
A = np.array([[2, 1], [1, 2.]])
ang = np.deg2rad(np.arange(0, 360, 22.5)); V = np.c_[np.cos(ang), np.sin(ang)]
def plane(s): P = Plot(s, 0.9, 1.3, 7.0, 6.5, (-3.5, 3.5), (-3.25, 3.25)); P.axes("", "", 0, 0); return P
def grid(P, M, a=.35):
    for k in range(-3, 4):
        for L in (np.array([[k, -3], [k, 3.]]), np.array([[-3, k], [3., k]])):
            Q = L @ M.T; t = np.linspace(0, 1, 60)[:, None]; R = Q[0] + (Q[1] - Q[0]) * t
            x, y = R.T; ok = (abs(x) < 3.5) & (abs(y) < 3.25); x = np.where(ok, x, np.nan); P.s.line(P.X(x), P.Y(y), BLUE, 1.3, a)
def mat(s, a=1, M=("2   1", "1   2")):
    s.text(11.9, 6.6, "A  =", 32, INK, a, ha="right"); s.text(13, 6.6, "\n".join(M), 32, YEL, a)
    s.line([12.25, 12.1, 12.1, 12.25], [7.3, 7.3, 5.9, 5.9], INK, 3, a); s.line([13.75, 13.9, 13.9, 13.75], [7.3, 7.3, 5.9, 5.9], INK, 3, a)
def b1(s, p):
    P = plane(s); grid(P, np.eye(2)); mat(s, ramp(p, .3, .45))
    for v in V: P.arrow(0, 0, *v, color=MUTE, lw=3)
    s.text(12.1, 4.3, "A moves every arrow.\nMost change direction.", 25, INK, ramp(p, .5, .65))
    s.note("Which arrows will keep pointing along the same line?", ramp(p, .7, .85), YEL)
def b2(s, p):
    k = ramp(p, .05, .6); M = np.eye(2) * (1 - k) + A * k; P = plane(s); grid(P, M); mat(s)
    for i, v in enumerate(V):
        on = i % 8 in (2, 6); c = (YEL if i % 8 == 2 else GRN) if on and k > .95 else MUTE
        w = M @ v; P.arrow(0, 0, *w, color=c, lw=5 if c != MUTE else 2.5)
    s.text(12.1, 4.4, "Two lines survive.", 27, INK, ramp(p, .65, .8))
def b3(s, p):
    P = plane(s); mat(s); k = ramp(p, .1, .4)
    P.arrow(0, 0, 1, 1, color=MUTE, lw=9); P.arrow(0, 0, 1 + 2 * k, 1 + 2 * k, color=YEL, lw=5); P.text(2.0, 2.75, "×3", 30, YEL, ramp(p, .35, .45))
    P.arrow(0, 0, 1, -1, color=GRN, lw=5); P.text(1.5, -1.3, "×1", 30, GRN, ramp(p, .6, .7))
    s.text(12.1, 4.6, r"$A\,(1,1)=(3,3)$", 32, YEL, ramp(p, .3, .45)); s.text(12.1, 3.5, r"$A\,(1,-1)=(1,-1)$", 32, GRN, ramp(p, .6, .7))
    s.note("Eigenvector: the direction kept.   Eigenvalue: the stretch along it.", ramp(p, .78, .9))
def b4(s, p):
    s.text(8, 6.4, r"$A v=\lambda v$", 48, INK, ramp(p, 0, .15)); s.text(8, 4.9, r"$(A-\lambda I)\,v=0,\ \ v\neq 0$", 44, INK, ramp(p, .22, .36))
    s.text(8, 3.4, r"$\det(A-\lambda I)=(2-\lambda)^2-1=0$", 44, INK, ramp(p, .5, .62)); s.text(8, 2.0, r"$\lambda=3\ \ \mathrm{or}\ \ \lambda=1$", 44, YEL, ramp(p, .75, .88))
def b5(s, p):
    t = np.pi / 2 * ramp(p, .25, .7); R = np.array([[np.cos(t), -np.sin(t)], [np.sin(t), np.cos(t)]]); P = plane(s); grid(P, R)
    for v in V[::2]: P.arrow(0, 0, *(2 * R @ v), color=PUR, lw=4)
    mat(s, 1, ("0  –1", "1   0")); s.text(12.1, 4.3, "A quarter turn.", 27, INK, ramp(p, .2, .35))
    s.note("Does any real direction survive? Take your answer to the tutor.", ramp(p, .6, .75), YEL)
BEATS = [
 ("A matrix moves every arrow in the plane. Most arrows end up pointing somewhere new. But a few may stay on their own line. For this matrix, which directions do you think survive?", b1, 4),
 ("Watch. The grid stretches along one diagonal. Nearly every arrow swings toward it. Only two lines hold still: the two diagonals.", b2, 0),
 ("The arrow one, one becomes three, three. Same direction, three times longer. The arrow one, minus one does not change at all. These are eigenvectors, and the stretch factors, three and one, are their eigenvalues.", b3, 0),
 ("To find them without a picture, ask when A v equals lambda v. Move everything to one side. A nonzero v can only solve this if the determinant is zero. That gives lambda equals three, or one.", b4, 0),
 ("Your turn. This matrix turns the plane by ninety degrees. Does any real arrow stay on its own line? What should the determinant equation tell you?", b5, 2)]
