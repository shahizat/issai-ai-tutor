<!-- lesson
id: gradient-descent
title: "Gradient descent: choosing the step size"
courses: [CSCI 494, CSCI 447]
subskills: ["gradient/SGD & optimizers", "logistic regression & loss surfaces"]
aliases: ["gradient descent", "learning rate", "step size", "sgd", "optimizer", "divergence", "градиентный спуск", "скорость обучения", "градиенттік түсу"]
review: pending-faculty-review
-->

# Gradient descent: choosing the step size

**Before you watch:** write down your own answer to the question in the first 20 seconds of the video. A wrong guess is useful, no guess is not.

[![Opening question of the video: Gradient descent: choosing the step size](preview.gif)](https://shahizat.github.io/issai-ai-tutor/watch.html?v=gradient-descent)

**[Watch the video with sound](https://shahizat.github.io/issai-ai-tutor/watch.html?v=gradient-descent)** (about 78 seconds, with captions) · [download it](video.mp4?raw=true)

The moving picture above is only the opening question, without sound.

## Key idea

Each step moves against the slope: $w\leftarrow w-\eta\,L'(w)$. The slope gives the **direction**. The step size $\eta$ decides whether you arrive.

For $L=w^2$ every step multiplies $w$ by $(1-2\eta)$. The run converges only if $|1-2\eta|<1$, so $0<\eta<1$. The limit depends on how sharply the loss curves, so it differs from one problem to another.

## Worked example

Start at $w=2$:

| $\eta$ | factor | first values of $w$ | result |
|---|---|---|---|
| 0.1 | 0.8 | 1.6, 1.28, … | slow |
| 0.5 | 0 | 0 | one step (only on this simple bowl) |
| 0.9 | −0.8 | −1.6, 1.28, … | zigzags, converges |
| 1.1 | −1.2 | −2.4, 2.88, … | diverges |

## Two traps

- “Going downhill always lowers the loss.”
  Ask yourself: At η = 1.1 we followed the slope and the loss went from 4 to 5.76. What went wrong?
- “The loss goes up, so the gradient must be wrong.”
  Ask yourself: What would you change first to test that idea cheaply?

## Try it

**Predict first:** At $\eta=1.0$ exactly, starting from $w=2$: what does the run do?

```python
def run(eta, w=2.0, steps=6):
    path = [w]
    for _ in range(steps):
        w = w - eta * 2 * w          # slope of w**2 is 2w
        path.append(round(w, 3))
    return path

for eta in (0.1, 0.5, 0.9, 1.0, 1.1):
    print(eta, run(eta))
```

Runs with plain Python 3, nothing to install.

**Then:** Change the loss to `5 * w**2` (slope `10 * w`). Predict the largest step size that still converges.

## Open question

For $L=w_1^2+10\,w_2^2$, which direction limits the step size? What does that do to progress in the other one?

Take your answer, and your reason, back to the tutor. The answer is not on this page on purpose.

<details>
<summary>Video transcript</summary>

Our loss is w². The slope at any point is two w. Gradient descent takes a step downhill: subtract the slope, times a step size called eta. Suppose we pick eta equal to one point one. What happens to the loss?

We start at two, where the loss is four. The step is so long that we fly over the minimum and land at minus two point four. The loss went up. The next step is worse. Following the slope downhill made things worse.

The algebra shows why. Every step multiplies w by one minus two eta. With a small eta, that factor shrinks w slowly. At one half it hits zero at once. At zero point nine it flips sign but still shrinks. At one point one it grows.

Here are three runs side by side. The small step creeps. The middle one lands immediately, which only happens because this bowl is so simple. The large one zigzags its way in.

Your turn. Real losses curve more in some directions than in others. Here, one direction is ten times steeper. Which direction limits the step size, and what does that do to progress in the other one?

</details>
