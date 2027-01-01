"""Animated figures for the example slides of MATH 273. Each function draws one frame; p runs from 0 to 1."""
import numpy as np
from engine import *


class Plane:
    """A small coordinate plane. `box` is the area on the slide, `lo`/`hi` the range of both axes."""
    def __init__(self, s, lo, hi, box=(8.7, 1.1, 6.3)):
        self.s, self.lo, self.hi, (self.x, self.y, self.w) = s, lo, hi, box; self.k = self.w / (hi - lo)
        for i in range(int(np.ceil(lo)), int(hi) + 1):
            for a, b in (((i, i), (lo, hi)), ((lo, hi), (i, i))): self.line(a, b, INK if i == 0 else "#2C3A5C", 2 if i == 0 else 1, z=3)
    def at(self, x, y): return self.x + (np.asarray(x) - self.lo) * self.k, self.y + (np.asarray(y) - self.lo) * self.k
    def line(self, x, y, c, lw=4, **kw): self.s.line(*self.at(x, y), c, lw, **kw)
    def vec(self, x, y, c, start=(0, 0), lw=5, a=1): self.s.arrow(*self.at(*start), *self.at(x, y), c, a, lw, z=6)
    def dot(self, x, y, c, size=150, a=1): self.s.dot(*self.at(x, y), c, size, a)
    def label(self, x, y, t, c, size=24, a=1, **kw): self.s.text(*self.at(x, y), t, size, c, a, **kw)


def row_reduction_and_linear_systems(s, p):
    P = Plane(s, -1, 4); q = ramp(p, .25, .6); x = np.array([-1, 3.0])
    P.line(x, 2 - x, BLUE, 7); P.label(2.1, 3.3, "x + y = 2", BLUE)
    if q: P.line([-1, -1 + 4 * q], [3, 3 - 4 * q], YEL, 4, ls="--", z=5); P.label(2.1, 2.6, "2x + 2y = 4", YEL, a=q)
    r = ramp(p, .7, 1)
    for a, b in ((0, 2), (1, 1), (2, 0)): P.dot(a, b, GRN, 220, r)


def matrix_algebra_and_inverses(s, p):
    P = Plane(s, -3, 3); q = ramp(p, .2, .9); g = np.arange(-2, 3); X, Y = map(np.ravel, np.meshgrid(g, g)); m = (X + Y) / 2
    P.line([-3, 3], [-3, 3], MUTE, 2, a=q)
    P.dot(X + (m - X) * q, Y + (m - Y) * q, [BLUE if a != b else YEL for a, b in zip(X, -Y)], 130)
    s.text(11.85, .6, "All five yellow points end at the origin", 20, YEL, ramp(p, .85, 1))


def determinants(s, p):
    P = Plane(s, -1, 4); q = ramp(p, .25, .85); w, h = 1 + q, 1 + 2 * q; x, y = P.at(0, 0)
    s.rect(x, y, w * P.k, h * P.k, BLUE, .45, BLUE, 3, 4); P.vec(w, 0, YEL); P.vec(0, h, GRN)
    P.label(w / 2, h / 2, f"area {w * h:.1f}".replace(".0", ""), INK, 24 if q > .2 else 17)


def vector_spaces_subspaces_and_basis(s, p):
    P = Plane(s, -1, 4); q = ramp(p, .35, .9)
    P.line([-1, 4], [-1, 4], GRN, 5); P.line([-1, 3], [0, 4], RED, 5); P.dot(0, 0, INK, 200)
    P.vec(1, 1, YEL, lw=7); P.label(1.35, .75, "(1, 1)", YEL, 21)
    if q > .01: t = 1 + 2 * q; P.vec(t, t, YEL, lw=4)
    P.label(3.3, 2.35, "y = x", GRN); P.label(.95, 3.3, "y = x + 1", RED)
    s.text(11.85, .6, "Only the green line passes through the origin", 20, INK, ramp(p, .6, .9))


def linear_transformations(s, p):
    P = Plane(s, -4, 4); t = np.pi / 2 * ramp(p, .25, .85); R = np.array([[np.cos(t), -np.sin(t)], [np.sin(t), np.cos(t)]])
    a, b, v = R @ [1, 0], R @ [0, 1], R @ [3, 2]
    P.line([0, 3 * a[0], v[0]], [0, 3 * a[1], v[1]], MUTE, 2, ls="--"); P.vec(*v, YEL); P.vec(*a, BLUE); P.vec(*b, GRN)
    done = ramp(p, .88, 1); P.label(2.9, 2.55, "(3, 2)", YEL, a=1 - ramp(p, .2, .3)); P.label(-2, 3.55, "(−2, 3)", YEL, a=done)
    s.text(11.85, .6, "3 steps along blue, then 2 along green, before and after", 20, MUTE)


def orthogonality_and_gram_schmidt(s, p):
    P = Plane(s, -1, 4); q, r = ramp(p, .2, .5), ramp(p, .6, .95)
    P.vec(3, 2, BLUE); P.label(1.5, 1.5, "v", BLUE, 28)
    if q > .02: P.vec(3 * q, 0, RED); P.line([3, 3], [2, 2 - 2 * q], MUTE, 2, ls="--"); P.label(2.1, -.45, "part along u", RED, 21, q)
    P.vec(1, 0, YEL, lw=7); P.label(.7, -.45, "u", YEL, 28)
    if r > .02: P.vec(0, 2 * r, GRN); P.label(-.45, 1.2, "rest", GRN, 21, r); P.line([.3, .3, 0], [0, .3, .3], INK, 2, a=r)


def eigenvalues_eigenvectors_and_diagonalization(s, p):
    P = Plane(s, -3.5, 3.5); q = ramp(p, .25, .85)
    for k in range(12):
        t = k * np.pi / 6; x, y = np.cos(t), np.sin(t); e = k % 3 == 0
        P.vec(x * (1 + q), y * (1 + 2 * q), YEL if e else BLUE, lw=6 if e else 3)
        if not e: P.line([0, 3.2 * x], [0, 3.2 * y], MUTE, 1, a=.5, ls=":")
    s.text(11.85, .6, "Yellow stays on its line. Blue turns away from the dotted line.", 20, INK, ramp(p, .7, .95))


def quadratic_forms(s, p):
    g = np.linspace(-1, 1, 13); ca, sa = np.cos(.6), np.sin(.6)
    for cx, f, c, name, a in ((9.7, lambda x, y: (x * x + 3 * y * y) / 2, GRN, "x² + 3y²: bowl", ramp(p, 0, .3)), (13.2, lambda x, y: x * x - y * y, RED, "x² − y²: saddle", ramp(p, .5, .8))):
        def pr(x, y): u, v = x * ca - y * sa, x * sa + y * ca; return cx + 1.2 * u, 3.6 + .5 * v + 1.1 * f(x, y)
        for i in g: s.line(*pr(np.full(13, i), g), c, 2, a); s.line(*pr(g, np.full(13, i)), c, 2, a)
        s.dot(*pr(0, 0), YEL, 160, a); s.text(cx, 1.7, name, 22, c, a)
