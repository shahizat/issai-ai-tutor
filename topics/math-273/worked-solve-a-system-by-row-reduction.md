# Worked example: solve a system by row reduction

MATH 273 Linear Algebra with Applications · [all topics](README.md) · [the idea behind it](row-reduction-and-linear-systems.md)

**The problem:** Solve x + y + z = 6, 2x + 3y + z = 11, and x - y + 2z = 5.

Try the first step on paper before you look.

**[Watch the worked example](https://shahizat.github.io/issai-ai-tutor/watch.html?v=math-273/worked-solve-a-system-by-row-reduction)** (with sound and captions) · [download](https://github.com/shahizat/issai-ai-tutor/releases/download/videos-v1/math-273--worked-solve-a-system-by-row-reduction.mp4)

<details>
<summary>I have tried it: show all steps</summary>

**1. Write the augmented matrix**

Write only the numbers. Each row is one equation, and the last column holds the right side.

```math
\left[\begin{array}{rrr|r}1 & 1 & 1 & 6 \\ 2 & 3 & 1 & 11 \\ 1 & -1 & 2 & 5\end{array}\right]
```

> **Stop and think.** We want a zero below the first 1. What should we subtract from row 2?

**2. $R_2 - 2R_1$**

Subtract 2 times row 1 from row 2. The 2 becomes 0. Do it to the whole row, including the right side: 11 minus 12 is minus 1.

```math
\left[\begin{array}{rrr|r}1 & 1 & 1 & 6 \\ \mathbf{0} & 1 & -1 & -1 \\ 1 & -1 & 2 & 5\end{array}\right]
```

**3. $R_3 - R_1$**

Now subtract row 1 from row 3. The first column is finished.

```math
\left[\begin{array}{rrr|r}1 & 1 & 1 & 6 \\ 0 & 1 & -1 & -1 \\ \mathbf{0} & -2 & 1 & -1\end{array}\right]
```

> **Stop and think.** Which row should we use to remove the minus 2, and why not row 1?

**4. $R_3 + 2R_2$**

Use row 2. Row 1 would put a number back into the first column. Add 2 times row 2 to row 3.

```math
\left[\begin{array}{rrr|r}1 & 1 & 1 & 6 \\ 0 & 1 & -1 & -1 \\ 0 & \mathbf{0} & -1 & -3\end{array}\right]
```

**5. Row 3**

The matrix is now a staircase, so we can read it from the bottom. The last row says minus z equals minus 3. So z is 3.

```math
-z = -3 \quad\Rightarrow\quad z = 3
```

**6. Row 2**

The middle row says y minus z equals minus 1. With z equal to 3, y is 2.

```math
y - 3 = -1 \quad\Rightarrow\quad y = 2
```

**7. Row 1**

The first row says x plus 2 plus 3 equals 6. So x is 1.

```math
x + 2 + 3 = 6 \quad\Rightarrow\quad x = 1
```

**8. Check in equation 3**

Always check in an original equation, and not in the one you used last. Take the third: 1 minus 2 plus 6 is 5. Correct.

```math
1 - 2 + 2\cdot 3 = 5
```

</details>

## Your turn

Solve x + 2y = 5 and 3x + 5y = 13 in the same way.

Take your steps, and not only the result, back to the tutor.

<sub>AI-drafted. The results were checked by code. Waiting for faculty review. Source: `content/worked/math-273.txt`</sub>
