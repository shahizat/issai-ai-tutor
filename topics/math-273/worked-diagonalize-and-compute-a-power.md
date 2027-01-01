# Worked example: diagonalize and compute a power

MATH 273 Linear Algebra with Applications · [all topics](README.md) · [the idea behind it](eigenvalues-eigenvectors-and-diagonalization.md)

**The problem:** Let A have rows (4, 1) and (2, 3). Diagonalize A, and use this to find A to the power 3.

Try the first step on paper before you look.

**[Watch the worked example](https://shahizat.github.io/issai-ai-tutor/watch.html?v=math-273/worked-diagonalize-and-compute-a-power)** (with sound and captions) · [download](https://github.com/shahizat/issai-ai-tutor/releases/download/videos-v1/math-273--worked-diagonalize-and-compute-a-power.mp4)

<details>
<summary>I have tried it: show all steps</summary>

**1. What we know**

From the eigenvalue example we know: 5 with eigenvector (1, 1), and 2 with eigenvector (1, -2).

```math
\lambda = 5:\ \left[\begin{array}{r}1 \\ 1\end{array}\right] \qquad \lambda = 2:\ \left[\begin{array}{r}1 \\ -2\end{array}\right]
```

**2. Build P and D**

Put the eigenvectors in the columns of P, and the eigenvalues on the diagonal of D.

```math
P = \left[\begin{array}{rr}1 & 1 \\ 1 & -2\end{array}\right] ,\quad D = \left[\begin{array}{rr}5 & 0 \\ 0 & 2\end{array}\right]
```

> **Stop and think.** May you write the 2 first and the 5 second in D?

**3. The inverse of P**

Yes, but then you must swap the columns of P too. The order in both must match. Next, find the inverse of P. Its determinant is minus 3.

```math
P^{-1} = \frac{1}{3}\, \left[\begin{array}{rr}2 & 1 \\ 1 & -1\end{array}\right]
```

**4. Why powers are easy**

Now the power. In the middle, each P inverse meets a P, and they cancel. Only the outer ones remain.

```math
A^3 = P D P^{-1}\, P D P^{-1}\, P D P^{-1} = P D^3 P^{-1}
```

**5. Power of D**

The power of a diagonal matrix is easy: 5 to the power 3 is 125, and 2 to the power 3 is 8.

```math
D^3 = \left[\begin{array}{rr}125 & 0 \\ 0 & 8\end{array}\right]
```

**6. Multiply from the left**

Multiply P by D to the power 3. This scales the columns of P by 125 and by 8.

```math
P D^3 = \left[\begin{array}{rr}125 & 8 \\ 125 & -16\end{array}\right]
```

**7. Finish**

Multiply by the inverse and divide by 3. For the first entry: 250 plus 8 is 258, and a third of it is 86.

```math
A^3 = \frac{1}{3}\, \left[\begin{array}{rr}125 & 8 \\ 125 & -16\end{array}\right] \left[\begin{array}{rr}2 & 1 \\ 1 & -1\end{array}\right] = \left[\begin{array}{rr}86 & 39 \\ 78 & 47\end{array}\right]
```

> **Stop and think.** For the third power, direct multiplication is just as fast. When does this method win?

**8. Check the trace**

For high powers. The power 100 needs the same few steps, only with 5 to the 100 and 2 to the 100. A quick check: the diagonal 86 plus 47 is 133, which is 125 plus 8.

```math
86 + 47 = 133 = 5^3 + 2^3
```

</details>

## Your turn

Let A have rows (3, 1) and (0, 2). Use its eigenvectors (1, 0) and (1, -1) to find A to the power 4.

Take your steps, and not only the result, back to the tutor.

<sub>AI-drafted. The results were checked by code. Waiting for faculty review. Source: `content/worked/math-273.txt`</sub>
