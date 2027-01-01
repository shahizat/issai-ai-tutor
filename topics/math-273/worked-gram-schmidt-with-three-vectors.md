# Worked example: Gram-Schmidt with three vectors

MATH 273 Linear Algebra with Applications · [all topics](README.md) · [the idea behind it](orthogonality-and-gram-schmidt.md)

**The problem:** Make an orthogonal basis from (1, 1, 0), (2, 0, 1) and (2, 2, 3).

Try the first step on paper before you look.

**[Watch the worked example](https://shahizat.github.io/issai-ai-tutor/watch.html?v=math-273/worked-gram-schmidt-with-three-vectors)** (with sound and captions) · [download](https://github.com/shahizat/issai-ai-tutor/releases/download/videos-v1/math-273--worked-gram-schmidt-with-three-vectors.mp4)

<details>
<summary>I have tried it: show all steps</summary>

**1. First vector**

Keep the first vector as it is.

```math
u_1 = \left[\begin{array}{r}1 \\ 1 \\ 0\end{array}\right]
```

**2. Part of the second vector along the first**

How much of the second vector lies along the first? The dot product is 2, and u1 with itself is also 2. So the factor is 1.

```math
\frac{v_2\cdot u_1}{u_1\cdot u_1} = \frac{2}{2} = 1
```

**3. Subtract it**

Subtract that part. What remains is the second direction.

```math
u_2 = \left[\begin{array}{r}2 \\ 0 \\ 1\end{array}\right] - 1\cdot \left[\begin{array}{r}1 \\ 1 \\ 0\end{array}\right] = \left[\begin{array}{r}1 \\ -1 \\ 1\end{array}\right]
```

> **Stop and think.** Before you go on: how do you check that u1 and u2 are perpendicular?

**4. Check**

Take the dot product: 1 minus 1 plus 0 is 0. Check this at each step, because an error here spoils everything that follows.

```math
u_1\cdot u_2 = 1 - 1 + 0 = 0
```

**5. Third vector: two parts**

The third vector has a part along both. Along u1 the factor is 4 over 2, which is 2. Along u2 it is 3 over 3, which is 1.

```math
\frac{v_3\cdot u_1}{u_1\cdot u_1} = \frac{4}{2} = 2 ,\quad \frac{v_3\cdot u_2}{u_2\cdot u_2} = \frac{3}{3} = 1
```

**6. Subtract both**

Subtract both parts. This gives (-1, 1, 2).

```math
u_3 = \left[\begin{array}{r}2 \\ 2 \\ 3\end{array}\right] - 2\, \left[\begin{array}{r}1 \\ 1 \\ 0\end{array}\right] - 1\cdot \left[\begin{array}{r}1 \\ -1 \\ 1\end{array}\right] = \left[\begin{array}{r}-1 \\ 1 \\ 2\end{array}\right]
```

**7. Check**

Check against both earlier vectors. Both dot products are zero.

```math
u_3\cdot u_1 = -1 + 1 = 0 ,\quad u_3\cdot u_2 = -1 - 1 + 2 = 0
```

**8. Lengths**

If you need an orthonormal basis, divide each vector by its length. Do this at the end, so that you do not carry square roots through the work.

```math
\|u_1\| = \sqrt{2} ,\quad \|u_2\| = \sqrt{3} ,\quad \|u_3\| = \sqrt{6}
```

</details>

## Your turn

Make an orthogonal pair from (1, 2, 2) and (3, 3, 0).

Take your steps, and not only the result, back to the tutor.

<sub>AI-drafted. The results were checked by code. Waiting for faculty review. Source: `content/worked/math-273.txt`</sub>
