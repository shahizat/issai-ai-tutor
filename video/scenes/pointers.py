from engine import *
LESSON, TITLE, COURSES = "pointers", "Pointers: why swap() does nothing", "CSCI 151"
def code(s, L, hi=None, y=6.9):
    s.box(.7, y - len(L) * .62 - .1, 6.9, len(L) * .62 + .65)
    for i, t in enumerate(L):
        if hi is not None and i == hi: s.rect(.85, y - i * .62 - .29, 6.6, .58, "#34456B")
        s.text(1.05, y - i * .62, t, 21, INK, ha="left", mono=True)
def cell(s, x, y, name, val, addr, c=BLUE, a=1):
    s.box(x, y, 1.9, 1.2, PANEL, c, a, 3); s.text(x + .95, y + .6, val, 29, INK, a); s.text(x + .95, y + 1.5, name, 22, c, a, mono=True); s.text(x + .95, y - .28, addr, 15, MUTE, a)
bad = ["void swap(int x, int y) {", "    int t = x;", "    x = y;", "    y = t;", "}", "", "int a = 3, b = 7;", "swap(a, b);"]
good = ["void swap(int *p, int *q) {", "    int t = *p;", "    *p = *q;", "    *q = t;", "}", "", "int a = 3, b = 7;", "swap(&a, &b);"]
def frames(s, a2=1):
    s.text(8.4, 6.6, "main", 20, MUTE, ha="left"); s.text(8.4, 3.55, "swap", 20, MUTE, a2, ha="left"); s.line([8.3, 15.3], [3.95, 3.95], MUTE, 1.5, a2, "--")
def b1(s, p):
    code(s, bad, 7 if p > .5 else 6); frames(s, 0); cell(s, 9.9, 4.9, "a", "3", "0x100"); cell(s, 13, 4.9, "b", "7", "0x104")
    s.note("After swap(a, b), what are a and b?", ramp(p, .65, .8), YEL)
def b2(s, p):
    k = ramp(p, .5, .7); code(s, bad, 7 if p < .35 else 2 if p < .6 else 3); frames(s)
    cell(s, 9.9, 4.9, "a", "3", "0x100"); cell(s, 13, 4.9, "b", "7", "0x104"); a = ramp(p, .1, .25)
    cell(s, 9.9, 1.9, "x", "3" if k < .5 else "7", "0x200", RED, a); cell(s, 13, 1.9, "y", "7" if k < .5 else "3", "0x204", RED, a)
    s.note("x and y are copies. a and b never changed.", ramp(p, .78, .9), RED)
def b3(s, p):
    k = p > .72; code(s, good, 7 if p < .5 else 2 if p < .78 else 3); frames(s)
    cell(s, 9.9, 4.9, "a", "7" if k else "3", "0x100"); cell(s, 13, 4.9, "b", "3" if p > .85 else "7", "0x104"); a = ramp(p, .15, .3)
    cell(s, 9.9, 1.9, "p", "0x100", "0x200", GRN, a); cell(s, 13, 1.9, "q", "0x104", "0x208", GRN, a)
    al = ramp(p, .3, .42); s.arrow(9.75, 2.5, 9.75, 5.4, GRN, al, rad=-.25); s.arrow(15.05, 2.5, 15.05, 5.4, GRN, al, rad=.25)
def b4(s, p):
    for i, (c, t, col) in enumerate([("&a", "the address of a", BLUE), ("int *p", "p holds the address of an int", GRN), ("*p", "the int at that address", YEL)]):
        a = ramp(p, .05 + i * .25, .2 + i * .25); y = 5.9 - i * 1.55; s.box(2, y - .55, 3.2, 1.1, PANEL, col, a); s.text(3.6, y, c, 30, col, a, mono=True); s.text(5.9, y, t, 28, INK, a, ha="left")
    s.note("C always passes copies. A copied address still leads to the original.", ramp(p, .8, .92))
def b5(s, p):
    code(s, ["void make(int *p) {", "    p = malloc(sizeof(int));", "    *p = 42;", "}", "", "int *r = NULL;", "make(r);", "printf(\"%d\", *r);"], 6)
    s.text(11.8, 5.3, "make() was given\na copy of r.", 28, INK, ramp(p, .25, .4)); s.text(11.8, 3.3, "What is r afterwards?", 28, YEL, ramp(p, .5, .65))
    s.note("Predict, then take your answer to the tutor.", ramp(p, .7, .85), YEL)
BEATS = [
 ("Here is a swap function in C. It takes two integers and exchanges them. We start with a equal to three, and b equal to seven, and then we call it. What are a and b afterwards?", b1, 4),
 ("When you call a function, C copies the values. So x and y are new boxes in new places. The function swaps the copies perfectly, and then throws them away. The originals never changed.", b2, 0),
 ("Now pass the addresses instead. P holds the address of a. Q holds the address of b. Writing to star p follows the arrow, and changes a itself. Then star q changes b. This time the swap is real.", b3, 0),
 ("Three symbols to keep apart. Ampersand a is the address of a. Int star p declares a variable that holds an address. Star p, in use, is the value found there. C still passes a copy, but a copied address leads to the original.", b4, 0),
 ("Your turn. This function allocates memory and stores the address in p. After the call, what does r hold? And how would you fix it?", b5, 2)]
