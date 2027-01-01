# Worked example: classify a quadratic form

MATH 273 Linear Algebra with Applications · [all topics](README.md) · [the idea behind it](quadratic-forms.md)

**The problem:** Is 2x^2 + 4xy + 5y^2 a bowl, a dome or a saddle? Find its main directions.

Try the first step on paper before you look.

**[Watch the worked example](https://shahizat.github.io/issai-ai-tutor/watch.html?v=math-273/worked-classify-a-quadratic-form)** (with sound and captions) · [download](https://github.com/shahizat/issai-ai-tutor/releases/download/videos-v1/math-273--worked-classify-a-quadratic-form.mp4)

<details>
<summary>I have tried it: show all steps</summary>

**1. The diagonal**

First find the symmetric matrix. The numbers with x squared and y squared go on the diagonal.

```math
q = 2x^2 + 4xy + 5y^2 \quad\Rightarrow\quad \left[\begin{array}{rr}2 & ? \\ ? & 5\end{array}\right]
```

> **Stop and think.** The term 4xy has to appear in two places. What goes in each?

**2. Split the mixed term**

Half of it, so 2 in each place. When you multiply out, x times y appears twice, and 2 plus 2 is 4.

```math
A = \left[\begin{array}{rr}2 & \mathbf{2} \\ \mathbf{2} & 5\end{array}\right]
```

**3. Eigenvalues**

Find the eigenvalues. The sum of the diagonal is 7, and the determinant is 10 minus 4, which is 6.

```math
\lambda^2 - 7\lambda + 6 = (\lambda-1)(\lambda-6) = 0
```

**4. Read the signs**

The eigenvalues are 1 and 6. Both are positive, so the form is positive everywhere except at the origin. It is a bowl.

```math
\lambda = 1,\ 6 \quad\Rightarrow\quad \mathrm{bowl}
```

**5. Main directions**

The main directions are the eigenvectors. For 1, the equation x plus 2y equals 0 gives (2, -1). For 6, we get (1, 2). They are perpendicular. For a symmetric matrix, eigenvectors of different eigenvalues always are.

```math
\lambda = 1:\ \left[\begin{array}{r}2 \\ -1\end{array}\right] \qquad \lambda = 6:\ \left[\begin{array}{r}1 \\ 2\end{array}\right]
```

> **Stop and think.** In which of the two directions is the bowl steeper?

**6. Compare**

Along (1, 2), because 6 is the larger eigenvalue.

```math
\mathrm{flat:}\ \left[\begin{array}{r}2 \\ -1\end{array}\right] \qquad \mathrm{steep:}\ \left[\begin{array}{r}1 \\ 2\end{array}\right]
```

**7. Check**

Check with numbers. Both vectors have length squared 5. At (2, -1) the form is 8 minus 8 plus 5, which is 5: 1 times 5. At (1, 2) it is 2 plus 8 plus 20, which is 30: 6 times 5.

```math
q(2,-1) = 5 = 1\cdot 5 ,\quad q(1,2) = 30 = 6\cdot 5
```

</details>

## Your turn

Classify the form x^2 + 6xy + y^2.

Take your steps, and not only the result, back to the tutor.

<sub>AI-drafted. The results were checked by code. Waiting for faculty review. Source: `content/worked/math-273.txt`</sub>
