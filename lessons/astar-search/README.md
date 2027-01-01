<!-- lesson
id: astar-search
title: "A* search: a hint about the goal"
courses: [CSCI 390]
subskills: ["uninformed & informed (A*) search", "agent data structures & heuristics"]
aliases: ["a*", "a star", "a-star", "heuristic search", "informed search", "admissible", "эвристический поиск", "алгоритм a*", "эвристика"]
review: pending-faculty-review
-->

# A* search: a hint about the goal

**Before you watch:** write down your own answer to the question in the first 20 seconds of the video. A wrong guess is useful, no guess is not.

[![Opening question of the video: A* search: a hint about the goal](preview.gif)](https://shahizat.github.io/issai-ai-tutor/watch.html?v=astar-search)

**[Watch the video with sound](https://shahizat.github.io/issai-ai-tutor/watch.html?v=astar-search)** (about 69 seconds, with captions) · [download it](video.mp4?raw=true)

The moving picture above is only the opening question, without sound.

## Key idea

A* always opens the cell with the smallest

$$f(n)=g(n)+h(n)$$

where $g$ is the cost so far and $h$ an estimate of the cost still to come. If $h$ **never overestimates** (it is *admissible*), A* returns a cheapest path. With $h=0$ it turns into uniform-cost search.

(If you never reopen visited cells, you need the slightly stronger condition of *consistency*. Manhattan distance on this grid satisfies both.)

## Worked example

In the video's grid, both methods find an 18-step path. Uniform-cost search opens 167 cells, A* with Manhattan distance opens 107. The hint saves work, but the answer is equally good.

## Two traps

- “A* goes straight for the goal.”
  Ask yourself: If it only looked at h, what would it do at a wall?
- “A bigger h is always better.”
  Ask yourself: What promise about the path do you lose if h is too large?

## Try it

**Predict first:** An empty 15 × 15 grid, with the start in the middle and the goal 6 cells to the right. How many cells does each method open?

```python
import heapq

def search(use_hint, size=15, start=(7, 7), goal=(13, 7)):
    def h(c):
        return abs(c[0] - goal[0]) + abs(c[1] - goal[1]) if use_hint else 0
    queue, best, opened = [(h(start), 0, start)], {start: 0}, set()
    while queue:
        _, minus_g, cell = heapq.heappop(queue)
        if cell in opened:
            continue
        opened.add(cell)
        if cell == goal:
            return -minus_g, len(opened)
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nxt = (cell[0] + dx, cell[1] + dy)
            g = -minus_g + 1
            if 0 <= nxt[0] < size and 0 <= nxt[1] < size and g < best.get(nxt, 10**9):
                best[nxt] = g
                heapq.heappush(queue, (g + h(nxt), -g, nxt))

print("uniform cost (steps, opened):", search(False))
print("A*           (steps, opened):", search(True))
```

Runs with plain Python 3, nothing to install.

**Then:** Move the goal to `(13, 13)`. A* now opens many more cells. Look at the value of f across the rectangle between start and goal, and explain why.

## Open question

Suppose you use $f=g+3h$. What might you gain, and what do you lose?

Take your answer, and your reason, back to the tutor. The answer is not on this page on purpose.

<details>
<summary>Video transcript</summary>

We want the shortest path from S to G, around a wall. Uniform-cost search always opens the cell closest to the start. How much of this grid do you think it opens before reaching the goal?

It opens 167 cells. It finds a shortest path, but it spreads out in every direction, including directly away from the goal. It knows where it has been, and nothing about where it is going.

A* adds a hint. For each cell, take the steps so far, called g, and add an estimate of the steps remaining, called h. Always open the cell with the smallest total.

Same grid, same goal. This time it opens 107 cells, and the path is just as short. Notice that it still explores near the wall. The hint ignores walls, so it can be too hopeful.

Being too hopeful is safe. If h never overestimates, the path is guaranteed shortest. Your turn. Suppose we triple h, so that it can overestimate. What might you gain, and what do you lose?

</details>
