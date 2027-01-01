# Worked example: find the matrix of a linear map

MATH 273 Linear Algebra with Applications · [all topics](README.md) · [the idea behind it](linear-transformations.md)

**The problem:** A linear map T sends (1, 1) to (3, 1) and (1, -1) to (1, 3). Find its matrix.

Try the first step on paper before you look.

**[Watch the worked example](https://shahizat.github.io/issai-ai-tutor/watch.html?v=math-273/worked-find-the-matrix-of-a-linear-map)** (with sound and captions) · [download](https://github.com/shahizat/issai-ai-tutor/releases/download/videos-v1/math-273--worked-find-the-matrix-of-a-linear-map.mp4)

<details>
<summary>I have tried it: show all steps</summary>

**1. What we know**

The columns of the matrix are the images of the standard vectors e1 and e2. But we were given the images of two other vectors.

```math
T\left[\begin{array}{r}1 \\ 1\end{array}\right] = \left[\begin{array}{r}3 \\ 1\end{array}\right] ,\quad T\left[\begin{array}{r}1 \\ -1\end{array}\right] = \left[\begin{array}{r}1 \\ 3\end{array}\right]
```

> **Stop and think.** How can you build (1, 0) from (1, 1) and (1, -1)?

**2. Build the first standard vector**

Add them and take half. The second parts cancel.

```math
\left[\begin{array}{r}1 \\ 0\end{array}\right] = \frac{1}{2}\, \left[\begin{array}{r}1 \\ 1\end{array}\right] + \frac{1}{2}\, \left[\begin{array}{r}1 \\ -1\end{array}\right]
```

**3. Use linearity**

T is linear, so do the same with the images. Add (3, 1) and (1, 3), and take half. This gives (2, 2).

```math
T\left[\begin{array}{r}1 \\ 0\end{array}\right] = \frac{1}{2}\, \left[\begin{array}{r}3 \\ 1\end{array}\right] + \frac{1}{2}\, \left[\begin{array}{r}1 \\ 3\end{array}\right] = \left[\begin{array}{r}2 \\ 2\end{array}\right]
```

**4. The second standard vector**

For (0, 1), subtract and take half. Half of (3, 1) minus (1, 3) is (1, -1).

```math
T\left[\begin{array}{r}0 \\ 1\end{array}\right] = \frac{1}{2}\, \left[\begin{array}{r}3 \\ 1\end{array}\right] - \frac{1}{2}\, \left[\begin{array}{r}1 \\ 3\end{array}\right] = \left[\begin{array}{r}1 \\ -1\end{array}\right]
```

**5. Put the images in columns**

Put the two images in the columns. This is the matrix of T.

```math
A = \left[\begin{array}{rr}2 & 1 \\ 2 & -1\end{array}\right]
```

**6. Check**

Check with what we were given. A times (1, 1) is (3, 1). A times (1, -1) is (1, 3). Both are right.

```math
\left[\begin{array}{rr}2 & 1 \\ 2 & -1\end{array}\right] \left[\begin{array}{r}1 \\ 1\end{array}\right] = \left[\begin{array}{r}3 \\ 1\end{array}\right] ,\quad \left[\begin{array}{rr}2 & 1 \\ 2 & -1\end{array}\right] \left[\begin{array}{r}1 \\ -1\end{array}\right] = \left[\begin{array}{r}1 \\ 3\end{array}\right]
```

> **Stop and think.** Would it work if the second given vector were (2, 2)?

**7. Needed: a basis**

No. It is a multiple of the first, so it tells us nothing new. You need the images of a basis.

```math
\left[\begin{array}{r}1 \\ 1\end{array}\right] ,\ \left[\begin{array}{r}2 \\ 2\end{array}\right] \quad\mathrm{are\ dependent}
```

</details>

## Your turn

A linear map sends (1, 0) to (1, 2) and (1, 1) to (4, 2). Find its matrix.

Take your steps, and not only the result, back to the tutor.

<sub>AI-drafted. The results were checked by code. Waiting for faculty review. Source: `content/worked/math-273.txt`</sub>
