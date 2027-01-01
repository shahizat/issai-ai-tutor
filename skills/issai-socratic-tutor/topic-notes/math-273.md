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
**Worked example:** [solve a system by row reduction](https://github.com/shahizat/issai-ai-tutor/blob/main/topics/math-273/worked-solve-a-system-by-row-reduction.md) · [video](https://shahizat.github.io/issai-ai-tutor/watch.html?v=math-273/worked-solve-a-system-by-row-reduction)
**Practice problem:** Solve x + 2y = 5 and 3x + 5y = 13 in the same way.
**Practice answer:** x = 1, y = 2. Row 2 minus 3 times row 1 gives -y = -2.
**Worked example:** [a system with infinitely many solutions](https://github.com/shahizat/issai-ai-tutor/blob/main/topics/math-273/worked-a-system-with-infinitely-many-solutions.md) · [video](https://shahizat.github.io/issai-ai-tutor/watch.html?v=math-273/worked-a-system-with-infinitely-many-solutions)
**Practice problem:** Find all solutions of x + 3y - z = 2 and 2x + 6y - z = 7.
**Practice answer:** z = 3, x = 5 - 3t, y = t. Row 2 minus 2 times row 1 gives z = 3.

## Matrix algebra and inverses

Send: [topic page](https://github.com/shahizat/issai-ai-tutor/blob/main/topics/math-273/matrix-algebra-and-inverses.md) · [video](https://shahizat.github.io/issai-ai-tutor/watch.html?v=math-273/matrix-algebra-and-inverses)

**Ask:** Does A times B equal B times A for matrices? Think of "rotate" and "stretch sideways".
**Answer:** Usually not. Matrices are actions, and the order of two actions can change the result.
**Hint:** Take a square. Stretch it sideways and then turn it by 90 degrees. Now swap the order.
**Example:** A matrix that flattens the plane onto a line has no inverse: many points land on the same place.
**Trap to probe:** The inverse of AB is the inverse of A times the inverse of B.
**Open question:** You put on socks and then shoes. What does this say about the inverse of AB?
**Open answer:** Undo in reverse order: the inverse of AB is the inverse of B times the inverse of A.
**Worked example:** [find an inverse](https://github.com/shahizat/issai-ai-tutor/blob/main/topics/math-273/worked-find-an-inverse.md) · [video](https://shahizat.github.io/issai-ai-tutor/watch.html?v=math-273/worked-find-an-inverse)
**Practice problem:** Find the inverse of the matrix with rows (1, 2) and (3, 7), and check it.
**Practice answer:** Rows (7, -2) and (-3, 1).

## Determinants

Send: [topic page](https://github.com/shahizat/issai-ai-tutor/blob/main/topics/math-273/determinants.md) · [video](https://shahizat.github.io/issai-ai-tutor/watch.html?v=math-273/determinants)

**Ask:** A 2 by 2 matrix has determinant 0. What does it do to the unit square?
**Answer:** It flattens it to a line segment or a point, so the area becomes 0. That is why the matrix has no inverse.
**Hint:** The determinant is the factor by which areas change. What is a shape with area 0?
**Example:** The diagonal matrix with entries 2 and 3 has determinant 6: a unit square becomes a 2 by 3 rectangle.
**Trap to probe:** The determinant of A + B is the sum of the determinants.
**Open question:** You double every entry of a 3 by 3 matrix. What happens to the determinant?
**Open answer:** It is multiplied by 8, because each of three directions is scaled by 2.
**Worked example:** [a determinant by row reduction](https://github.com/shahizat/issai-ai-tutor/blob/main/topics/math-273/worked-a-determinant-by-row-reduction.md) · [video](https://shahizat.github.io/issai-ai-tutor/watch.html?v=math-273/worked-a-determinant-by-row-reduction)
**Practice problem:** Find the determinant of the matrix with rows (1, 2, 0), (3, 7, 1) and (0, 1, 4).
**Practice answer:** 3. Row 2 minus 3 times row 1 gives (0, 1, 1), then row 3 minus row 2 gives (0, 0, 3).

## Vector spaces, subspaces and basis

Send: [topic page](https://github.com/shahizat/issai-ai-tutor/blob/main/topics/math-273/vector-spaces-subspaces-and-basis.md) · [video](https://shahizat.github.io/issai-ai-tutor/watch.html?v=math-273/vector-spaces-subspaces-and-basis)

**Ask:** Is the line y = x + 1 a subspace of the plane?
**Answer:** No. It does not contain the origin. Also, adding two of its points gives a point that is off the line.
**Hint:** Every subspace has to contain one particular vector. Which one?
**Example:** The line y = x is a subspace with basis (1, 1). Its dimension is 1, although it sits in a plane.
**Trap to probe:** Any three vectors in three-dimensional space form a basis.
**Open question:** Two different bases of the same space: can they have different numbers of vectors?
**Open answer:** No. Every basis of a space has the same number of vectors. That number is the dimension.
**Worked example:** [bases of the column space and null space](https://github.com/shahizat/issai-ai-tutor/blob/main/topics/math-273/worked-bases-of-the-column-space-and-null-space.md) · [video](https://shahizat.github.io/issai-ai-tutor/watch.html?v=math-273/worked-bases-of-the-column-space-and-null-space)
**Practice problem:** Find both bases for the matrix with rows (1, 3) and (2, 6).
**Practice answer:** Column space: (1, 2). Null space: (-3, 1).

## Linear independence

Send: [topic page](https://github.com/shahizat/issai-ai-tutor/blob/main/topics/math-273/linear-independence.md) · [video](https://shahizat.github.io/issai-ai-tutor/watch.html?v=math-273/linear-independence)

**Ask:** One vector is (1, 2) and the other is (2, 4). Can you reach every point of the plane by adding multiples of them?
**Answer:** No. The second is twice the first, so all combinations stay on one line. The vectors are dependent.
**Hint:** Draw both arrows from the origin. Does the second one give you a new direction?
**Example:** (1, 2) and (2, 4) are dependent: 2 times the first minus the second is zero. Turn the second to (2, 1), and together they reach the whole plane.
**Trap to probe:** Three vectors are independent if no two of them are parallel.
**Open question:** Can three vectors in the plane ever be independent?
**Open answer:** No. Two independent vectors already reach the whole plane, so the third is a combination of them. At most n vectors can be independent in n dimensions.

## Change of coordinates

Send: [topic page](https://github.com/shahizat/issai-ai-tutor/blob/main/topics/math-273/change-of-coordinates.md) · [video](https://shahizat.github.io/issai-ai-tutor/watch.html?v=math-273/change-of-coordinates)

**Ask:** A point has coordinates (1, 3) on normal graph paper. You turn and stretch the grid, but the point stays where it is. Do its coordinates change?
**Answer:** Yes. Coordinates say how many steps to take along each basis vector. With new basis vectors, the same point needs other numbers of steps.
**Hint:** A distance is 2 metres or 200 centimetres. What changed, and what did not?
**Example:** Take the basis (1, 1) and (-1, 1). The point (1, 3) is 2 steps along the first and 1 step along the second. Its new coordinates are (2, 1).
**Trap to probe:** The coordinates of a vector are the vector itself.
**Open question:** What are the coordinates of the first basis vector in its own basis?
**Open answer:** (1, 0). It takes one step along itself and none along the other, in any basis.

## Linear transformations

Send: [topic page](https://github.com/shahizat/issai-ai-tutor/blob/main/topics/math-273/linear-transformations.md) · [video](https://shahizat.github.io/issai-ai-tutor/watch.html?v=math-273/linear-transformations)

**Ask:** You know where a linear map sends (1, 0) and (0, 1). Can you find where it sends (3, 2)?
**Answer:** Yes. It is 3 times the first image plus 2 times the second, because a linear map keeps sums and multiples.
**Hint:** Write (3, 2) using only the two vectors you know about.
**Example:** If (1, 0) goes to (0, 1) and (0, 1) goes to (-1, 0), the map is a turn by 90 degrees. Then (3, 2) goes to (-2, 3).
**Trap to probe:** Any function whose graph is a straight line is a linear map.
**Open question:** Is moving every point one unit to the right a linear map?
**Open answer:** No. It moves the origin, and a linear map must send zero to zero. It is an affine map.
**Worked example:** [find the matrix of a linear map](https://github.com/shahizat/issai-ai-tutor/blob/main/topics/math-273/worked-find-the-matrix-of-a-linear-map.md) · [video](https://shahizat.github.io/issai-ai-tutor/watch.html?v=math-273/worked-find-the-matrix-of-a-linear-map)
**Practice problem:** A linear map sends (1, 0) to (1, 2) and (1, 1) to (4, 2). Find its matrix.
**Practice answer:** Rows (1, 3) and (2, 0). The image of (0, 1) is (4, 2) minus (1, 2), which is (3, 0).

## Norm, distance and angle

Send: [topic page](https://github.com/shahizat/issai-ai-tutor/blob/main/topics/math-273/norm-distance-and-angle.md) · [video](https://shahizat.github.io/issai-ai-tutor/watch.html?v=math-273/norm-distance-and-angle)

**Ask:** You double a vector. What happens to its length, and what happens to its angle with another vector?
**Answer:** The length doubles and the angle stays the same. Scaling by a positive number changes only the length.
**Hint:** Draw the arrow (3, 4), then (6, 8). What is different, and what is the same?
**Example:** The vector (3, 4) has length 5. Divide it by 5, and you get (0.6, 0.8), which has the same direction and length 1.
**Trap to probe:** If the dot product of two vectors is large, they point in almost the same direction.
**Open question:** Search engines often compare texts by the angle between vectors, not by the distance. Why could this be better for a short and a long text on the same topic?
**Open answer:** A longer text gives a longer vector, so the distance is large although the direction, the mix of words, is similar. The angle ignores length.

## Orthogonality and Gram-Schmidt

Send: [topic page](https://github.com/shahizat/issai-ai-tutor/blob/main/topics/math-273/orthogonality-and-gram-schmidt.md) · [video](https://shahizat.github.io/issai-ai-tutor/watch.html?v=math-273/orthogonality-and-gram-schmidt)

**Ask:** Two vectors point in almost the same direction. How can you get two perpendicular vectors that span the same plane?
**Answer:** Keep the first. From the second, subtract its projection on the first. What remains is perpendicular to the first.
**Hint:** Split the second vector into a part along the first and a rest. Which part do you keep?
**Example:** Take u = (1, 0) and v = (3, 2). The part of v along u is (3, 0). The rest, (0, 2), is perpendicular to u.
**Trap to probe:** Perpendicular vectors must have length 1.
**Open question:** What does Gram-Schmidt produce if the second vector is a multiple of the first?
**Open answer:** The zero vector. This shows that the vectors were dependent and added no new direction.
**Worked example:** [Gram-Schmidt with three vectors](https://github.com/shahizat/issai-ai-tutor/blob/main/topics/math-273/worked-gram-schmidt-with-three-vectors.md) · [video](https://shahizat.github.io/issai-ai-tutor/watch.html?v=math-273/worked-gram-schmidt-with-three-vectors)
**Practice problem:** Make an orthogonal pair from (1, 2, 2) and (3, 3, 0).
**Practice answer:** (1, 2, 2) and (2, 1, -2). The factor is 9/9 = 1.

## Eigenvalues, eigenvectors and diagonalization

Send: [topic page](https://github.com/shahizat/issai-ai-tutor/blob/main/topics/math-273/eigenvalues-eigenvectors-and-diagonalization.md) · [video](https://shahizat.github.io/issai-ai-tutor/watch.html?v=math-273/eigenvalues-eigenvectors-and-diagonalization)

**Ask:** You apply a matrix 100 times to one of its eigenvectors, and the eigenvalue is 1/2. What is left?
**Answer:** The same direction, multiplied by (1/2) to the power 100, so almost zero.
**Hint:** What happens to an eigenvector after one step? And after two?
**Example:** The diagonal matrix with entries 2 and 3 has eigenvectors along the axes. Its tenth power scales them by 2 to the 10 and 3 to the 10.
**Trap to probe:** Every matrix can be diagonalized.
**Open question:** Which real 2 by 2 matrix has no real eigenvectors, and why can you see it without calculation?
**Open answer:** A rotation by 90 degrees, or any angle other than 0 or 180. Every direction is turned, so none keeps its line.
**Worked example:** [eigenvalues and eigenvectors](https://github.com/shahizat/issai-ai-tutor/blob/main/topics/math-273/worked-eigenvalues-and-eigenvectors.md) · [video](https://shahizat.github.io/issai-ai-tutor/watch.html?v=math-273/worked-eigenvalues-and-eigenvectors)
**Practice problem:** Find the eigenvalues and eigenvectors of the matrix with rows (3, 1) and (0, 2).
**Practice answer:** 3 with (1, 0), and 2 with (1, -1).
**Worked example:** [diagonalize and compute a power](https://github.com/shahizat/issai-ai-tutor/blob/main/topics/math-273/worked-diagonalize-and-compute-a-power.md) · [video](https://shahizat.github.io/issai-ai-tutor/watch.html?v=math-273/worked-diagonalize-and-compute-a-power)
**Practice problem:** Let A have rows (3, 1) and (0, 2). Use its eigenvectors (1, 0) and (1, -1) to find A to the power 4.
**Practice answer:** Rows (81, 65) and (0, 16).

## Similarity

Send: [topic page](https://github.com/shahizat/issai-ai-tutor/blob/main/topics/math-273/similarity.md) · [video](https://shahizat.github.io/issai-ai-tutor/watch.html?v=math-273/similarity)

**Ask:** Two people describe the same linear map, but each uses a different basis. They get different matrices. What should the two matrices have in common?
**Answer:** Everything that belongs to the map itself: the eigenvalues, the determinant, the trace and the rank.
**Hint:** Does the amount by which the map scales areas depend on who describes it?
**Example:** The matrix with rows (2, 1) and (1, 2) stretches one diagonal by 3 and leaves the other unchanged. Along those two axes it is simply the diagonal matrix with entries 3 and 1.
**Trap to probe:** Two matrices with the same eigenvalues are always similar.
**Open question:** The matrix with rows (1, 1) and (0, 1) has the same eigenvalues as the identity matrix. Are the two similar?
**Open answer:** No. P inverse times I times P is always I, so the identity is similar only to itself. Equal eigenvalues are necessary but not enough.

## Quadratic forms

Send: [topic page](https://github.com/shahizat/issai-ai-tutor/blob/main/topics/math-273/quadratic-forms.md) · [video](https://shahizat.github.io/issai-ai-tutor/watch.html?v=math-273/quadratic-forms)

**Ask:** Look at x squared minus y squared near the origin. Is the origin a minimum, a maximum or neither?
**Answer:** Neither. Along x it rises and along y it falls, so it is a saddle.
**Hint:** Walk along the x axis, then along the y axis. Do you go up or down?
**Example:** x squared plus 3 y squared has eigenvalues 1 and 3. It is a bowl, steeper along y.
**Trap to probe:** If all entries of the matrix are positive, the form is always positive.
**Open question:** A matrix has first row (1, 2) and second row (2, 1). All entries are positive. Is its form a bowl?
**Open answer:** No. The eigenvalues are 3 and minus 1. For x = 1 and y = -1 the form gives minus 2, so it is a saddle.
**Worked example:** [classify a quadratic form](https://github.com/shahizat/issai-ai-tutor/blob/main/topics/math-273/worked-classify-a-quadratic-form.md) · [video](https://shahizat.github.io/issai-ai-tutor/watch.html?v=math-273/worked-classify-a-quadratic-form)
**Practice problem:** Classify the form x^2 + 6xy + y^2.
**Practice answer:** A saddle. The matrix has rows (1, 3) and (3, 1), with eigenvalues 4 and -2.

