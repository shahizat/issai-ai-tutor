# Tutor notes: Eigenvectors: directions that survive

For the tutor only. Do not show this file to the student, and do not quote an **Answer** before step 5 of the friction ladder.
Lesson: `eigenvectors`

## predict

**Ask:** A = [[4, 0], [0, 2]]. What does A do to the arrow (1, 0), and is it an eigenvector?
**Answer:** It becomes (4, 0): same line, 4 times longer. So yes, with eigenvalue 4.
**Hint 1:** Multiply it out. Where does (1, 0) land?
**Hint 2:** Compare the direction before and after. Did it leave its line?
**Leak:** `\(4,\s*0\)|eigenvalue (is |of )?4|\byes\b`

## explain

**Ask:** Why do we set det(A − λI) equal to zero, and not to some other number?
**Answer:** We need a nonzero v with (A − λI)v = 0. If the determinant were nonzero the matrix would be invertible and v = 0 would be the only solution.
**Hint 1:** If A − λI were invertible, what could you do to both sides of (A − λI)v = 0?
**Hint 2:** How many solutions does an invertible system with zero on the right have?
**Leak:** `only.*(zero|trivial) (solution|vector)|only solution|singular`

## transfer

**Ask:** The matrix [[0, −1], [1, 0]] rotates the plane by 90°. Does it have a real eigenvector?
**Answer:** No. Every nonzero arrow turns off its line. det gives λ² + 1 = 0, which has no real solution (λ = ±i).
**Hint 1:** Draw (1, 0) and its image. Are they on the same line?
**Hint 2:** Write out the determinant equation. What would λ² have to equal?
**Leak:** `\bno\b(?! single)|λ²\s*\+\s*1|±\s*i\b|complex`

## worked example with a gap

For A = [[3, 0], [0, 5]]: A(0, 1) = (0, 5) = 5·(0, 1), so the stretch factor is 5. Now multiply your matrix by your arrow. What multiple of the arrow do you get, if any?

## misconceptions

- “An eigenvector does not change.” Probe: (1, 1) became (3, 3). What changed, and what did not?
- “A matrix has exactly one eigenvector per eigenvalue.” Probe: If (1, 1) is an eigenvector, what does A do to (2, 2)?
