# Tutor notes: A* search: a hint about the goal

For the tutor only. Do not show this file to the student, and do not quote an **Answer** before step 5 of the friction ladder.
Lesson: `astar-search`

## predict

**Ask:** You run A* with h = 0 everywhere. Which algorithm do you get?
**Answer:** Uniform-cost search (Dijkstra's algorithm): with h = 0, f = g.
**Hint 1:** Put h = 0 into f = g + h. What is left?
**Hint 2:** Which search always opens the cell with the smallest cost so far?
**Leak:** `uniform[- ]cost|dijkstra`

## explain

**Ask:** Why does A* still find a shortest path when h underestimates the remaining distance?
**Answer:** An underestimate never makes the cells on the best path look worse than they are, so they are opened before any costlier route to the goal is accepted.
**Hint 1:** Suppose a longer route has reached the goal in the queue. What is the f of the next cell on the best path, compared with it?
**Hint 2:** If h is too small, can a good cell ever look too expensive?
**Leak:** `never (makes|look|overestimat)|before (any|a|the) (costl|long|wors)`

## transfer

**Ask:** You use f = g + 3h with a Manhattan h. What might you gain and what do you lose?
**Answer:** It usually opens fewer cells and runs faster, but 3h can overestimate, so the path is no longer guaranteed shortest (here it costs at most 3 times the best).
**Hint 1:** Which matters more now, the distance already travelled or the hint?
**Hint 2:** Can 3h be larger than the true remaining distance?
**Leak:** `(no longer|not|lose).*(guarant|short|optimal)|fewer (cells|nodes)`

## worked example with a gap

A cell has g = 4. The true remaining cost is 6, and h = 5, so f = 9, while the real total is 10. Here f is below the real total. What would f be if h were 9, and which promise breaks?

## misconceptions

- “A* goes straight for the goal.” Probe: If it only looked at h, what would it do at a wall?
- “A bigger h is always better.” Probe: What promise about the path do you lose if h is too large?
