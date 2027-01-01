# Tutor notes: MATH 273 Linear Algebra with Applications

For the tutor only. Do not quote an **Answer** before step 5 of the friction ladder.

## Row reduction and linear systems

Send: [topic page](https://github.com/shahizat/issai-ai-tutor/blob/main/topics/math-273/row-reduction-and-linear-systems.md) · [video](https://shahizat.github.io/issai-ai-tutor/watch.html?v=math-273/row-reduction-and-linear-systems)

**Ask:** The last row after row reduction is: zero, zero, zero, and 5 on the right side. What does this say about the system?
**Answer:** It has no solution. The row says 0 = 5, which is impossible.
**Hint:** Write that last row as an equation with x, y and z.
**Example:** x + y = 2 and 2x + 2y = 4 reduce to one real equation. Every point on that line is a solution.
**Trap to probe:** Two equations with two unknowns always have exactly one solution.
**Open question:** A system has more unknowns than equations. Which of the three cases is impossible?
**Open answer:** Exactly one solution. There is at least one free variable, so there are either no solutions or infinitely many.

## Matrix algebra and inverses

Send: [topic page](https://github.com/shahizat/issai-ai-tutor/blob/main/topics/math-273/matrix-algebra-and-inverses.md) · [video](https://shahizat.github.io/issai-ai-tutor/watch.html?v=math-273/matrix-algebra-and-inverses)

**Ask:** Does A times B equal B times A for matrices? Think of "rotate" and "stretch sideways".
**Answer:** Usually not. Matrices are actions, and the order of two actions can change the result.
**Hint:** Take a square. Stretch it sideways and then turn it by 90 degrees. Now swap the order.
**Example:** A matrix that flattens the plane onto a line has no inverse: many points land on the same place.
**Trap to probe:** The inverse of AB is the inverse of A times the inverse of B.
**Open question:** You put on socks and then shoes. What does this say about the inverse of AB?
**Open answer:** Undo in reverse order: the inverse of AB is the inverse of B times the inverse of A.

## Determinants

Send: [topic page](https://github.com/shahizat/issai-ai-tutor/blob/main/topics/math-273/determinants.md) · [video](https://shahizat.github.io/issai-ai-tutor/watch.html?v=math-273/determinants)

**Ask:** A 2 by 2 matrix has determinant 0. What does it do to the unit square?
**Answer:** It flattens it to a line segment or a point, so the area becomes 0. That is why the matrix has no inverse.
**Hint:** The determinant is the factor by which areas change. What is a shape with area 0?
**Example:** The diagonal matrix with entries 2 and 3 has determinant 6: a unit square becomes a 2 by 3 rectangle.
**Trap to probe:** The determinant of A + B is the sum of the determinants.
**Open question:** You double every entry of a 3 by 3 matrix. What happens to the determinant?
**Open answer:** It is multiplied by 8, because each of three directions is scaled by 2.

## Vector spaces, subspaces and basis

Send: [topic page](https://github.com/shahizat/issai-ai-tutor/blob/main/topics/math-273/vector-spaces-subspaces-and-basis.md) · [video](https://shahizat.github.io/issai-ai-tutor/watch.html?v=math-273/vector-spaces-subspaces-and-basis)

**Ask:** Is the line y = x + 1 a subspace of the plane?
**Answer:** No. It does not contain the origin. Also, adding two of its points gives a point that is off the line.
**Hint:** Every subspace has to contain one particular vector. Which one?
**Example:** The line y = x is a subspace with basis (1, 1). Its dimension is 1, although it sits in a plane.
**Trap to probe:** Any three vectors in three-dimensional space form a basis.
**Open question:** Two different bases of the same space: can they have different numbers of vectors?
**Open answer:** No. Every basis of a space has the same number of vectors. That number is the dimension.

## Linear transformations

Send: [topic page](https://github.com/shahizat/issai-ai-tutor/blob/main/topics/math-273/linear-transformations.md) · [video](https://shahizat.github.io/issai-ai-tutor/watch.html?v=math-273/linear-transformations)

**Ask:** You know where a linear map sends (1, 0) and (0, 1). Can you find where it sends (3, 2)?
**Answer:** Yes. It is 3 times the first image plus 2 times the second, because a linear map keeps sums and multiples.
**Hint:** Write (3, 2) using only the two vectors you know about.
**Example:** If (1, 0) goes to (0, 1) and (0, 1) goes to (-1, 0), the map is a turn by 90 degrees. Then (3, 2) goes to (-2, 3).
**Trap to probe:** Any function whose graph is a straight line is a linear map.
**Open question:** Is moving every point one unit to the right a linear map?
**Open answer:** No. It moves the origin, and a linear map must send zero to zero. It is an affine map.

## Orthogonality and Gram-Schmidt

Send: [topic page](https://github.com/shahizat/issai-ai-tutor/blob/main/topics/math-273/orthogonality-and-gram-schmidt.md) · [video](https://shahizat.github.io/issai-ai-tutor/watch.html?v=math-273/orthogonality-and-gram-schmidt)

**Ask:** Two vectors point in almost the same direction. How can you get two perpendicular vectors that span the same plane?
**Answer:** Keep the first. From the second, subtract its projection on the first. What remains is perpendicular to the first.
**Hint:** Split the second vector into a part along the first and a rest. Which part do you keep?
**Example:** Take u = (1, 0) and v = (3, 2). The part of v along u is (3, 0). The rest, (0, 2), is perpendicular to u.
**Trap to probe:** Perpendicular vectors must have length 1.
**Open question:** What does Gram-Schmidt produce if the second vector is a multiple of the first?
**Open answer:** The zero vector. This shows that the vectors were dependent and added no new direction.

## Eigenvalues, eigenvectors and diagonalization

Send: [topic page](https://github.com/shahizat/issai-ai-tutor/blob/main/topics/math-273/eigenvalues-eigenvectors-and-diagonalization.md) · [video](https://shahizat.github.io/issai-ai-tutor/watch.html?v=math-273/eigenvalues-eigenvectors-and-diagonalization)

**Ask:** You apply a matrix 100 times to one of its eigenvectors, and the eigenvalue is 1/2. What is left?
**Answer:** The same direction, multiplied by (1/2) to the power 100, so almost zero.
**Hint:** What happens to an eigenvector after one step? And after two?
**Example:** The diagonal matrix with entries 2 and 3 has eigenvectors along the axes. Its tenth power scales them by 2 to the 10 and 3 to the 10.
**Trap to probe:** Every matrix can be diagonalized.
**Open question:** Which real 2 by 2 matrix has no real eigenvectors, and why can you see it without calculation?
**Open answer:** A rotation by 90 degrees, or any angle other than 0 or 180. Every direction is turned, so none keeps its line.

## Quadratic forms

Send: [topic page](https://github.com/shahizat/issai-ai-tutor/blob/main/topics/math-273/quadratic-forms.md) · [video](https://shahizat.github.io/issai-ai-tutor/watch.html?v=math-273/quadratic-forms)

**Ask:** Look at x squared minus y squared near the origin. Is the origin a minimum, a maximum or neither?
**Answer:** Neither. Along x it rises and along y it falls, so it is a saddle.
**Hint:** Walk along the x axis, then along the y axis. Do you go up or down?
**Example:** x squared plus 3 y squared has eigenvalues 1 and 3. It is a bowl, steeper along y.
**Trap to probe:** If all entries of the matrix are positive, the form is always positive.
**Open question:** A matrix has first row (1, 2) and second row (2, 1). All entries are positive. Is its form a bowl?
**Open answer:** No. The eigenvalues are 3 and minus 1. For x = 1 and y = -1 the form gives minus 2, so it is a saddle.

