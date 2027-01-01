from engine import *
LESSON, TITLE, COURSES = "hash-tables", "Hash tables: when O(1) breaks", "CSCI 152 · CSCI 270"
SAY = {"O(1)": "constant time"}
K = [16, 24, 32, 40]
def table(s, m, keys, k, x0=1.0, w=1.72, y=5.1):
    for b in range(m): s.box(x0 + b * w, y, w - .15, .95, PANEL, MUTE, 1, 1.5); s.text(x0 + b * w + w / 2 - .07, y + 1.25, str(b), 20, MUTE)
    cnt = {}
    for i, v in enumerate(keys):
        b = v % m; d = cnt.get(b, 0); cnt[b] = d + 1; a = ramp(k, i, i + .8)
        tx, ty = x0 + b * w + w / 2 - .07, y + .47 - d * .98
        s.box(tx - .62, ty - .36 + (1 - a) * 1.6, 1.24, .76, RED if d else BLUE, None, a, z=4); s.text(tx, ty + .02 + (1 - a) * 1.6, str(v), 23, BG, a, weight="bold")
def b1(s, p):
    table(s, 8, [], 0); s.text(8, 7.15, "bucket = key mod 8", 27, INK, ramp(p, .2, .35), mono=True)
    for i, v in enumerate(K): a = ramp(p, .4 + i * .05, .5 + i * .05); s.box(4.2 + i * 2, 2.6, 1.6, 1, BLUE, None, a); s.text(5 + i * 2, 3.1, str(v), 27, BG, a, weight="bold")
    s.note("Where will these four keys land?", ramp(p, .7, .85), YEL)
def b2(s, p):
    table(s, 8, K, 4.2 * ramp(p, .05, .55)); s.text(8, 7.15, "bucket = key mod 8", 27, mono=True)
    s.text(9, 2.9, "All are multiples of 8.\nLookup must walk the whole chain: O(n).", 27, RED, ramp(p, .6, .75), ha="center")
def b3(s, p):
    table(s, 7, K, 4.2 * ramp(p, .25, .7), 1.9); s.text(8, 7.15, "bucket = key mod 7", 27, GRN, ramp(p, .1, .25), mono=True)
    s.text(8, 2.9, "Same keys, different hash, no collisions.", 28, GRN, ramp(p, .7, .85))
def b4(s, p):
    P = Plot(s, 2, 1.9, 8, 5.2, (0, 40), (0, 5.2)); P.axes("keys n", "average chain length  n / m"); k = ramp(p, .1, .55); t = np.linspace(0, 40 * k, 50); P.curve(t, t / 8, RED)
    P.text(31, 4.6, "m = 8 fixed", 22, RED, ramp(p, .4, .5), ha="right"); q = ramp(p, .62, .9)
    t = np.linspace(0, 40, 800); m = np.where(t < 8, 8, np.where(t < 16, 16, np.where(t < 32, 32, 64))); c = t <= 40 * q
    if c.sum() > 2: P.curve(t[c], (t / m)[c], GRN)
    P.text(33, 1.35, "resize when full", 22, GRN, q); s.text(13, 5.1, "load factor", 26, MUTE); s.text(13, 4.1, r"$\alpha=n/m$", 38, YEL, ramp(p, .1, .25))
    s.note("O(1) on average needs a spreading hash and a bounded load factor.", ramp(p, .85, .97))
def b5(s, p):
    s.text(8, 6, "1000 keys,  8 buckets,  no resizing", 36, INK, ramp(p, .05, .2)); s.text(8, 4.4, "perfectly even hash", 32, GRN, ramp(p, .25, .4))
    s.text(8, 2.8, "How long is each chain?\nWhat would resizing cost, and why is it worth it?", 28, YEL, ramp(p, .45, .6)); s.note("Take your answer to the tutor.", ramp(p, .7, .85), MUTE)
BEATS = [
 ("People say that hash tables have O(1) lookup. Let us break one. Eight buckets, and a simple rule: take the key modulo eight. Here are four keys. Where will they land?", b1, 4),
 ("Every one of them lands in bucket zero, because they are all multiples of eight. Our table has become a linked list. To find the last key, you walk past all the others.", b2, 0),
 ("The data did not change, but let us change the rule to modulo seven. Now each key gets its own bucket. A good hash function spreads the patterns that real data contains.", b3, 0),
 ("Spreading is not enough. With a fixed number of buckets, chains grow as you add keys. The load factor is keys divided by buckets. Good tables grow when it gets too high, which keeps chains short.", b4, 0),
 ("Your turn. A thousand keys, eight buckets, a perfectly even hash, and no resizing. How long is each chain? And resizing means moving every key. So why is it still worth it?", b5, 2)]
