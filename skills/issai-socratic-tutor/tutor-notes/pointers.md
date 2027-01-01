# Tutor notes: Pointers: why swap() does nothing

For the tutor only. Do not show this file to the student, and do not quote an **Answer** before step 5 of the friction ladder.
Lesson: `pointers`

## predict

**Ask:** int n = 5; void f(int x) { x = 9; } After f(n), what is n?
**Answer:** 5. x is a copy; changing it does not affect n.
**Hint 1:** Is x the same box in memory as n, or a new one?
**Hint 2:** What does C do with the value of n when the call starts?
**Leak:** `(still|n is|stays)\s*5|unchanged|\bcopy\b`

## explain

**Ask:** Inside swap(int *p, int *q), what is the difference between writing p = q and writing *p = *q?
**Answer:** p = q changes only the local pointer, so it has no effect on the caller. *p = *q copies the value at q's address into the variable p points to, which the caller sees.
**Hint 1:** Which of the two lines follows the arrow?
**Hint 2:** Draw a and b as boxes, with p and q as arrows. What moves in each case: an arrow or a number?
**Leak:** `only.*local|caller (sees|does)|changes the value`

## transfer

**Ask:** void make(int *p) { p = malloc(sizeof(int)); }  int *r = NULL; make(r); What is r afterwards, and how do you fix it?
**Answer:** r is still NULL, because p is a copy of r; the allocated memory leaks. Return the pointer, or take int **p and assign *p = malloc(...).
**Hint 1:** p is a parameter. What do you already know about parameters in C?
**Hint 2:** To change an int you passed its address. What would you pass to change a pointer?
**Leak:** `still null|remains null|\*\*|return the pointer`

## worked example with a gap

void zero(int *p) { *p = 0; } called as zero(&n) sets n to 0: the address is copied, and *p follows it back to n. In your case, what exactly was copied, and does the code follow it or overwrite it?

## misconceptions

- “C passes pointers by reference.” Probe: If you write p = NULL inside the function, what happens to the caller's pointer?
- “int *p and *p mean the same thing.” Probe: One creates a variable and the other uses it. Which is which?
