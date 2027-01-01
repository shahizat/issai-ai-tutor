# Worked example: find an inverse

MATH 273 Linear Algebra with Applications · [all topics](README.md) · [the idea behind it](matrix-algebra-and-inverses.md)

**The problem:** Find the inverse of the matrix with rows (2, 1) and (5, 3).

Try the first step on paper before you look.

**[Watch the worked example](https://shahizat.github.io/issai-ai-tutor/watch.html?v=math-273/worked-find-an-inverse)** (with sound and captions) · [download](https://github.com/shahizat/issai-ai-tutor/releases/download/videos-v1/math-273--worked-find-an-inverse.mp4)

<details>
<summary>I have tried it: show all steps</summary>

**1. Write A next to I**

Put the identity matrix next to A. Row operations that turn A into the identity will turn the identity into the inverse.

```math
\left[\begin{array}{rr|rr}2 & 1 & 1 & 0 \\ 5 & 3 & 0 & 1\end{array}\right]
```

**2. $R_2 - 2R_1$**

We want a 1 in the top left. Dividing by 2 gives fractions. Instead, subtract 2 times row 1 from row 2.

```math
\left[\begin{array}{rr|rr}2 & 1 & 1 & 0 \\ \mathbf{1} & 1 & -2 & 1\end{array}\right]
```

**3. Swap the rows**

Now swap the rows, and the 1 is where we want it.

```math
\left[\begin{array}{rr|rr}\mathbf{1} & 1 & -2 & 1 \\ 2 & 1 & 1 & 0\end{array}\right]
```

> **Stop and think.** What removes the 2 in the second row?

**4. $R_2 - 2R_1$**

Subtract 2 times row 1 from row 2. On the right, 1 minus minus 4 is 5. Take care with the signs here.

```math
\left[\begin{array}{rr|rr}1 & 1 & -2 & 1 \\ \mathbf{0} & -1 & 5 & -2\end{array}\right]
```

**5. $-1 \cdot R_2$**

Multiply row 2 by minus 1.

```math
\left[\begin{array}{rr|rr}1 & 1 & -2 & 1 \\ 0 & \mathbf{1} & -5 & 2\end{array}\right]
```

**6. $R_1 - R_2$**

Subtract row 2 from row 1. The left side is the identity, so the right side is the inverse.

```math
\left[\begin{array}{rr|rr}1 & \mathbf{0} & 3 & -1 \\ 0 & 1 & -5 & 2\end{array}\right]
```

> **Stop and think.** How can you be sure without trusting any of these steps?

**7. Check**

Multiply. A times its inverse must be the identity. First entry: 6 minus 5 is 1. Next to it: minus 2 plus 2 is 0. It works.

```math
\left[\begin{array}{rr}2 & 1 \\ 5 & 3\end{array}\right] \left[\begin{array}{rr}3 & -1 \\ -5 & 2\end{array}\right] = \left[\begin{array}{rr}1 & 0 \\ 0 & 1\end{array}\right]
```

</details>

## Your turn

Find the inverse of the matrix with rows (1, 2) and (3, 7), and check it.

Take your steps, and not only the result, back to the tutor.

<sub>AI-drafted. The results were checked by code. Waiting for faculty review. Source: `content/worked/math-273.txt`</sub>
