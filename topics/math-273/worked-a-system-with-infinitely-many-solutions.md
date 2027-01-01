# Worked example: a system with infinitely many solutions

MATH 273 Linear Algebra with Applications · [all topics](README.md) · [the idea behind it](row-reduction-and-linear-systems.md)

**The problem:** Find all solutions of x + 2y + z = 4 and 2x + 4y + 3z = 9.

Try the first step on paper before you look.

**[Watch the worked example](https://shahizat.github.io/issai-ai-tutor/watch.html?v=math-273/worked-a-system-with-infinitely-many-solutions)** (with sound and captions) · [download](https://github.com/shahizat/issai-ai-tutor/releases/download/videos-v1/math-273--worked-a-system-with-infinitely-many-solutions.mp4)

<details>
<summary>I have tried it: show all steps</summary>

**1. Write the augmented matrix**

There are three unknowns but only two equations. Write the augmented matrix.

```math
\left[\begin{array}{rrr|r}1 & 2 & 1 & 4 \\ 2 & 4 & 3 & 9\end{array}\right]
```

**2. $R_2 - 2R_1$**

Subtract 2 times row 1 from row 2. Look: both the 2 and the 4 disappear.

```math
\left[\begin{array}{rrr|r}1 & 2 & 1 & 4 \\ \mathbf{0} & \mathbf{0} & 1 & 1\end{array}\right]
```

> **Stop and think.** Which columns have a pivot, a first non-zero number in a row? Which column has none?

**3. Find the free variable**

Columns 1 and 3 have pivots. Column 2 has none, so y is free. We may choose it.

```math
\left[\begin{array}{rrr|r}\mathbf{1} & 2 & 1 & 4 \\ 0 & 0 & \mathbf{1} & 1\end{array}\right]
```

**4. $R_1 - R_2$**

Clear the number above the second pivot. Subtract row 2 from row 1.

```math
\left[\begin{array}{rrr|r}1 & 2 & \mathbf{0} & 3 \\ 0 & 0 & 1 & 1\end{array}\right]
```

**5. Let y = t**

Call the free variable t. Row 1 says x plus 2t equals 3. Row 2 says z equals 1.

```math
x = 3 - 2t,\quad y = t,\quad z = 1
```

**6. Write it as vectors**

Split it into a fixed part and a part with t. This is a line in space: a starting point and a direction.

```math
\left[\begin{array}{r}x \\ y \\ z\end{array}\right] = \left[\begin{array}{r}3 \\ 0 \\ 1\end{array}\right] + t\, \left[\begin{array}{r}-2 \\ 1 \\ 0\end{array}\right]
```

> **Stop and think.** How could you check infinitely many solutions at once?

**7. Check**

Check the two parts. The starting point must solve the system. The direction must give zero in both equations: minus 2 plus 2 is 0, and minus 4 plus 4 is 0.

```math
\left[\begin{array}{rrr}1 & 2 & 1 \\ 2 & 4 & 3\end{array}\right] \left[\begin{array}{r}3 \\ 0 \\ 1\end{array}\right] = \left[\begin{array}{r}4 \\ 9\end{array}\right] ,\quad \left[\begin{array}{rrr}1 & 2 & 1 \\ 2 & 4 & 3\end{array}\right] \left[\begin{array}{r}-2 \\ 1 \\ 0\end{array}\right] = \left[\begin{array}{r}0 \\ 0\end{array}\right]
```

</details>

## Your turn

Find all solutions of x + 3y - z = 2 and 2x + 6y - z = 7.

Take your steps, and not only the result, back to the tutor.

<sub>AI-drafted. The results were checked by code. Waiting for faculty review. Source: `content/worked/math-273.txt`</sub>
