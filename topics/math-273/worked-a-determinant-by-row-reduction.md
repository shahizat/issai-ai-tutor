# Worked example: a determinant by row reduction

MATH 273 Linear Algebra with Applications · [all topics](README.md) · [the idea behind it](determinants.md)

**The problem:** Find the determinant of the matrix with rows (2, 1, 3), (4, 5, 6) and (2, 4, 8).

Try the first step on paper before you look.

**[Watch the worked example](https://shahizat.github.io/issai-ai-tutor/watch.html?v=math-273/worked-a-determinant-by-row-reduction)** (with sound and captions) · [download](https://github.com/shahizat/issai-ai-tutor/releases/download/videos-v1/math-273--worked-a-determinant-by-row-reduction.mp4)

<details>
<summary>I have tried it: show all steps</summary>

**1. Start**

For a triangular matrix, the determinant is the product of the diagonal. So we make the matrix triangular and watch what each step does to the determinant.

```math
A = \left[\begin{array}{rrr}2 & 1 & 3 \\ 4 & 5 & 6 \\ 2 & 4 & 8\end{array}\right]
```

> **Stop and think.** Does adding a multiple of one row to another row change the determinant?

**2. $R_2 - 2R_1,\ \mathrm{same\ determinant}$**

No. It only slants the box, and the volume stays the same. Subtract 2 times row 1 from row 2.

```math
\left[\begin{array}{rrr}2 & 1 & 3 \\ \mathbf{0} & 3 & 0 \\ 2 & 4 & 8\end{array}\right]
```

**3. $R_3 - R_1,\ \mathrm{same\ determinant}$**

Subtract row 1 from row 3.

```math
\left[\begin{array}{rrr}2 & 1 & 3 \\ 0 & 3 & 0 \\ \mathbf{0} & 3 & 5\end{array}\right]
```

**4. $R_3 - R_2,\ \mathrm{same\ determinant}$**

Subtract row 2 from row 3. The matrix is triangular.

```math
\left[\begin{array}{rrr}\mathbf{2} & 1 & 3 \\ 0 & \mathbf{3} & 0 \\ 0 & 0 & \mathbf{5}\end{array}\right]
```

**5. Multiply the diagonal**

Multiply the diagonal: 2 times 3 times 5 is 30.

```math
\det A = 2\cdot 3\cdot 5 = 30
```

**6. Check by expansion**

Check with the expansion along the first row. 2 times 16, minus 1 times 20, plus 3 times 6. That is 32 minus 20 plus 18, which is 30.

```math
2(40-24) - 1(32-12) + 3(16-10) = 30
```

> **Stop and think.** What would change if you had swapped two rows or doubled one row on the way?

**7. Remember**

A swap changes the sign. Doubling a row doubles the determinant. If you use these steps, keep a note of them and undo them at the end.

```math
\mathrm{swap:}\ \times(-1) \qquad \mathrm{double\ a\ row:}\ \times 2
```

</details>

## Your turn

Find the determinant of the matrix with rows (1, 2, 0), (3, 7, 1) and (0, 1, 4).

Take your steps, and not only the result, back to the tutor.

<sub>AI-drafted. The results were checked by code. Waiting for faculty review. Source: `content/worked/math-273.txt`</sub>
