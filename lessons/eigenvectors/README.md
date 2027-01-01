<!-- lesson
id: eigenvectors
title: "Eigenvectors: directions that survive"
courses: [MATH 273]
subskills: ["eigenvalues, eigenvectors, diagonalization", "linear transformations"]
aliases: ["eigenvector", "eigenvalue", "diagonalization", "characteristic polynomial", "собственный вектор", "собственное значение", "меншікті вектор", "меншікті мән"]
review: pending-faculty-review
-->

# Eigenvectors: directions that survive

**Before you watch:** write down your own answer to the question in the first 20 seconds of the video. A wrong guess is useful, no guess is not.

[![Opening question of the video: Eigenvectors: directions that survive](preview.gif)](https://shahizat.github.io/issai-ai-tutor/watch.html?v=eigenvectors)

**[Watch the video with sound](https://shahizat.github.io/issai-ai-tutor/watch.html?v=eigenvectors)** (about 63 seconds, with captions) · [download it](video.mp4?raw=true)

The moving picture above is only the opening question, without sound.

## Key idea

A matrix usually turns an arrow as well as stretching it. An **eigenvector** is a nonzero arrow that stays on its own line; its **eigenvalue** is the stretch factor:

$$A\mathbf v=\lambda\mathbf v,\quad \mathbf v\neq\mathbf 0$$

Rearranged, $(A-\lambda I)\mathbf v=\mathbf 0$. A nonzero solution exists only if $\det(A-\lambda I)=0$.

## Worked example

For $A=\begin{bmatrix}2&1\\1&2\end{bmatrix}$:

1. $\det(A-\lambda I)=(2-\lambda)^2-1=0$, so $\lambda=3$ or $\lambda=1$.
2. $A(1,1)^T=(3,3)^T$: same line, 3 times longer.
3. $A(1,-1)^T=(1,-1)^T$: unchanged, so $\lambda=1$.

## Two traps

- “An eigenvector does not change.”
  Ask yourself: (1, 1) became (3, 3). What changed, and what did not?
- “A matrix has exactly one eigenvector per eigenvalue.”
  Ask yourself: If (1, 1) is an eigenvector, what does A do to (2, 2)?

## Try it

**Predict first:** Start from the arrow (1, 0), apply $A$ again and again, and rescale each time. Where will it end up pointing?

```python
def step(v):
    x, y = v
    x, y = 2 * x + y, x + 2 * y      # multiply by [[2, 1], [1, 2]]
    size = (x * x + y * y) ** 0.5
    return (x / size, y / size), size

v = (1.0, 0.0)
for i in range(8):
    v, stretch = step(v)
    print(i + 1, tuple(round(c, 4) for c in v), "stretch", round(stretch, 4))
```

Runs with plain Python 3, nothing to install.

**Then:** Start from `(1.0, -1.0)` instead. Explain why the result is different.

## Open question

The matrix $\begin{bmatrix}0&-1\\1&0\end{bmatrix}$ turns the plane by 90°. Does any real arrow stay on its own line? What does the determinant equation say?

Take your answer, and your reason, back to the tutor. The answer is not on this page on purpose.

<details>
<summary>Video transcript</summary>

A matrix moves every arrow in the plane. Most arrows end up pointing somewhere new. But a few may stay on their own line. For this matrix, which directions do you think survive?

Watch. The grid stretches along one diagonal. Nearly every arrow swings toward it. Only two lines hold still: the two diagonals.

The arrow one, one becomes three, three. Same direction, three times longer. The arrow one, minus one does not change at all. These are eigenvectors, and the stretch factors, three and one, are their eigenvalues.

To find them without a picture, ask when A v equals lambda v. Move everything to one side. A nonzero v can only solve this if the determinant is zero. That gives lambda equals three, or one.

Your turn. This matrix turns the plane by ninety degrees. Does any real arrow stay on its own line? What should the determinant equation tell you?

</details>
