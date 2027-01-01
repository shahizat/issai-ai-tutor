# Worked example: bases of the column space and null space

MATH 273 Linear Algebra with Applications · [all topics](README.md) · [the idea behind it](vector-spaces-subspaces-and-basis.md)

**The problem:** Find a basis of the column space and of the null space of the matrix with rows (1, 2, 1), (2, 4, 3) and (3, 6, 4).

Try the first step on paper before you look.

**[Watch the worked example](https://shahizat.github.io/issai-ai-tutor/watch.html?v=math-273/worked-bases-of-the-column-space-and-null-space)** (with sound and captions) · [download](https://github.com/shahizat/issai-ai-tutor/releases/download/videos-v1/math-273--worked-bases-of-the-column-space-and-null-space.mp4)

<details>
<summary>I have tried it: show all steps</summary>

**1. Start**

One row reduction answers both questions. Start with the matrix.

```math
A = \left[\begin{array}{rrr}1 & 2 & 1 \\ 2 & 4 & 3 \\ 3 & 6 & 4\end{array}\right]
```

**2. $R_2 - 2R_1,\ R_3 - 3R_1$**

Clear the first column: row 2 minus 2 times row 1, and row 3 minus 3 times row 1.

```math
\left[\begin{array}{rrr}1 & 2 & 1 \\ \mathbf{0} & 0 & 1 \\ \mathbf{0} & 0 & 1\end{array}\right]
```

**3. $R_3 - R_2,\ R_1 - R_2$**

Rows 2 and 3 are now equal. Subtract one from the other. Then subtract row 2 from row 1.

```math
\left[\begin{array}{rrr}\mathbf{1} & 2 & 0 \\ 0 & 0 & \mathbf{1} \\ 0 & 0 & 0\end{array}\right]
```

> **Stop and think.** The pivots are in columns 1 and 3. Do we take these columns from the reduced matrix or from A?

**4. Basis of the column space**

From A. Row operations change the column space, but they keep the relations between the columns. So columns 1 and 3 of A are a basis.

```math
\left[\begin{array}{r}1 \\ 2 \\ 3\end{array}\right] ,\quad \left[\begin{array}{r}1 \\ 3 \\ 4\end{array}\right]
```

**5. Solve A x = 0**

For the null space, solve A x = 0 with the reduced matrix. It says x plus 2y is 0, and z is 0. The variable y is free.

```math
x = -2y,\quad z = 0
```

**6. Basis of the null space**

Choose y equal to 1. This one vector is a basis of the null space.

```math
\left[\begin{array}{r}-2 \\ 1 \\ 0\end{array}\right]
```

**7. Check**

Check: multiply A by this vector. Each row gives zero, for example minus 2 plus 2 plus 0.

```math
\left[\begin{array}{rrr}1 & 2 & 1 \\ 2 & 4 & 3 \\ 3 & 6 & 4\end{array}\right] \left[\begin{array}{r}-2 \\ 1 \\ 0\end{array}\right] = \left[\begin{array}{r}0 \\ 0 \\ 0\end{array}\right]
```

**8. Rank and nullity**

Count the dimensions: 2 for the column space plus 1 for the null space is 3, the number of columns. This is always true.

```math
2 + 1 = 3
```

</details>

## Your turn

Find both bases for the matrix with rows (1, 3) and (2, 6).

Take your steps, and not only the result, back to the tutor.

<sub>AI-drafted. The results were checked by code. Waiting for faculty review. Source: `content/worked/math-273.txt`</sub>
