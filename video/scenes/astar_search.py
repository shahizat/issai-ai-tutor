from engine import *
import heapq
LESSON, TITLE, COURSES = "astar-search", "A* search: a hint about the goal", "CSCI 390"
SAY = {"A*": "A star"}
GW, GH = 17, 11; S, G = (3, 5), (13, 5); wall = {(9, y) for y in range(2, 9)}
def search(w):
    hq = [(0, 0, S)]; g = {S: 0}; par = {}; out = []; done = set(); c = 0
    while hq:
        _, _, u = heapq.heappop(hq)
        if u in done: continue
        done.add(u); out.append(u)
        if u == G: break
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            v = (u[0] + dx, u[1] + dy)
            if 0 <= v[0] < GW and 0 <= v[1] < GH and v not in wall and g[u] + 1 < g.get(v, 1e9):
                g[v] = g[u] + 1; par[v] = u; c += 1; h = abs(v[0] - G[0]) + abs(v[1] - G[1]); heapq.heappush(hq, (g[v] + w * h, c, v))
    path = [G]
    while path[-1] != S: path.append(par[path[-1]])
    return out, path[::-1]
DJ, PD = search(0); AS, PA = search(1)
def grid(s, x, y, q, seen=(), path=(), col=BLUE):
    for i in range(GW):
        for j in range(GH): s.rect(x + i * q, y + j * q, q * .92, q * .92, "#22304F" if (i, j) not in wall else MUTE)
    for k, (i, j) in enumerate(seen): s.rect(x + i * q, y + j * q, q * .92, q * .92, col, .55)
    if len(path) > 1: s.line([x + (i + .46) * q for i, _ in path], [y + (j + .46) * q for _, j in path], YEL, 6, z=6)
    for (i, j), c, t in ((S, GRN, "S"), (G, RED, "G")): s.rect(x + i * q, y + j * q, q * .92, q * .92, c, z=7); s.ax.text(x + (i + .46) * q, y + (j + .46) * q, t, fontsize=17, color=BG, weight="bold", ha="center", va="center", zorder=8)
def b1(s, p):
    grid(s, .8, 1.5, .55); s.text(13, 6.3, "S: start\nG: goal\ngrey: wall", 25, INK, ramp(p, .1, .25))
    s.text(13, 3.7, "Uniform-cost search\nalways opens the cell\nnearest to S.", 24, BLUE, ramp(p, .4, .55)); s.note("How much of the grid will it open before it reaches G?", ramp(p, .7, .85), YEL)
def b2(s, p):
    n = int(len(DJ) * ramp(p, .05, .7)); grid(s, .8, 1.5, .55, DJ[:n], PD if p > .78 else ())
    s.text(13, 5.2, f"{n}", 60, BLUE); s.text(13, 4.1, "cells opened", 24, MUTE); s.note("It spreads in every direction, even away from the goal.", ramp(p, .75, .9))
def b3(s, p):
    s.text(8, 6.1, r"$f(n)\ =\ g(n)\ +\ h(n)$", 56, INK, ramp(p, 0, .15))
    s.text(5.2, 4.2, "g: steps taken\nso far", 27, BLUE, ramp(p, .2, .35)); s.text(11.4, 4.2, "h: estimated steps\nstill to go", 27, YEL, ramp(p, .4, .55))
    s.note("Here h is the grid distance to G, ignoring walls.", ramp(p, .7, .85))
def b4(s, p):
    n = int(len(AS) * ramp(p, .1, .7)); grid(s, .8, 1.5, .55, AS[:n], PA if p > .78 else (), PUR)
    s.text(13, 5.6, f"{n}", 60, PUR); s.text(13, 4.5, "cells opened", 24, MUTE); s.text(13, 3.2, f"uniform cost: {len(DJ)}", 24, BLUE)
    s.note(f"Same shortest path, {len(PA) - 1} steps, with less searching.", ramp(p, .78, .92))
def b5(s, p):
    s.text(8, 6.2, "Admissible: h never overestimates", 36, GRN, ramp(p, .05, .2)); s.text(8, 4.9, "then A* returns a shortest path", 29, INK, ramp(p, .2, .35))
    s.text(8, 3.0, r"$f(n)=g(n)+3\,h(n)$", 46, RED, ramp(p, .5, .65)); s.note("What might you gain, and what do you lose? Tell the tutor.", ramp(p, .7, .85), YEL)
BEATS = [
 ("We want the shortest path from S to G, around a wall. Uniform-cost search always opens the cell closest to the start. How much of this grid do you think it opens before reaching the goal?", b1, 4),
 (f"It opens {len(DJ)} cells. It finds a shortest path, but it spreads out in every direction, including directly away from the goal. It knows where it has been, and nothing about where it is going.", b2, 0),
 ("A* adds a hint. For each cell, take the steps so far, called g, and add an estimate of the steps remaining, called h. Always open the cell with the smallest total.", b3, 0),
 (f"Same grid, same goal. This time it opens {len(AS)} cells, and the path is just as short. Notice that it still explores near the wall. The hint ignores walls, so it can be too hopeful.", b4, 0),
 ("Being too hopeful is safe. If h never overestimates, the path is guaranteed shortest. Your turn. Suppose we triple h, so that it can overestimate. What might you gain, and what do you lose?", b5, 2)]
