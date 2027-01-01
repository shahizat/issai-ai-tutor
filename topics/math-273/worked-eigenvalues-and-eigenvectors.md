# Worked example: eigenvalues and eigenvectors

MATH 273 Linear Algebra with Applications · [all topics](README.md) · [the idea behind it](eigenvalues-eigenvectors-and-diagonalization.md)

**The problem:** Find the eigenvalues and eigenvectors of the matrix with rows (4, 1) and (2, 3).

Try the first step on paper before you look.

**[Watch the worked example](https://shahizat.github.io/issai-ai-tutor/watch.html?v=math-273/worked-eigenvalues-and-eigenvectors)** (with sound and captions) · [download](https://github.com/shahizat/issai-ai-tutor/releases/download/videos-v1/math-273--worked-eigenvalues-and-eigenvectors.mp4)

<details>
<summary>I have tried it: show all steps</summary>

**1. Set up**

We look for a number lambda and a vector v that is not zero, so that A v equals lambda v. Move everything to one side.

```math
A v = \lambda v \quad\Rightarrow\quad (A - \lambda I)\,v = 0
```

> **Stop and think.** If a vector that is not zero is sent to zero, what must the determinant of that matrix be?

**2. The determinant must be zero**

It must be 0, because the matrix flattens a direction. This gives an equation for lambda.

```math
\det \left[\begin{array}{rr}4-\lambda & 1 \\ 2 & 3-\lambda\end{array}\right] = 0
```

**3. Solve for $\lambda$**

Multiply out: 4 minus lambda times 3 minus lambda, minus 2. That is lambda squared minus 7 lambda plus 10. It factors, so lambda is 5 or 2.

```math
\lambda^2 - 7\lambda + 10 = (\lambda-5)(\lambda-2) = 0
```

**4. $\lambda = 5$**

Take lambda equal to 5. Subtract 5 on the diagonal. Both rows say the same thing: x equals y.

```math
\left[\begin{array}{rr}-1 & 1 \\ 2 & -2\end{array}\right] \left[\begin{array}{r}x \\ y\end{array}\right] = \left[\begin{array}{r}0 \\ 0\end{array}\right] \quad\Rightarrow\quad v = \left[\begin{array}{r}1 \\ 1\end{array}\right]
```

**5. $\lambda = 2$**

Take lambda equal to 2. Both rows say 2x plus y equals 0. So one eigenvector is (1, -2).

```math
\left[\begin{array}{rr}2 & 1 \\ 2 & 1\end{array}\right] \left[\begin{array}{r}x \\ y\end{array}\right] = \left[\begin{array}{r}0 \\ 0\end{array}\right] \quad\Rightarrow\quad v = \left[\begin{array}{r}1 \\ -2\end{array}\right]
```

> **Stop and think.** The two rows were multiples of each other both times. Is this luck?

**6. A useful warning**

No. We chose lambda to make the determinant 0. If you find only the zero vector, then lambda is wrong.

```math
\mathrm{only}\ v = 0 \quad\Rightarrow\quad \mathrm{check}\ \lambda
```

**7. Check**

Check by multiplying. A times (1, 1) is (5, 5), and A times (1, -2) is (2, -4). Also, 5 plus 2 is 7, the sum of the diagonal.

```math
\left[\begin{array}{rr}4 & 1 \\ 2 & 3\end{array}\right] \left[\begin{array}{r}1 \\ 1\end{array}\right] = 5\, \left[\begin{array}{r}1 \\ 1\end{array}\right] ,\quad \left[\begin{array}{rr}4 & 1 \\ 2 & 3\end{array}\right] \left[\begin{array}{r}1 \\ -2\end{array}\right] = 2\, \left[\begin{array}{r}1 \\ -2\end{array}\right]
```

</details>

## Your turn

Find the eigenvalues and eigenvectors of the matrix with rows (3, 1) and (0, 2).

Take your steps, and not only the result, back to the tutor.

<sub>AI-drafted. The results were checked by code. Waiting for faculty review. Source: `content/worked/math-273.txt`</sub>
