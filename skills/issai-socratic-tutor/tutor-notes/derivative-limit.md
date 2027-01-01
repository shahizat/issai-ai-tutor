# Tutor notes: The derivative as a limit

For the tutor only. Do not show this file to the student, and do not quote an **Answer** before step 5 of the friction ladder.
Lesson: `derivative-limit`

## predict

**Ask:** For f(x) = x², the slope between x = 3 and x = 3 + h simplifies to an expression in h. What number does it approach as h shrinks?
**Answer:** 6. The quotient is (6h + h²)/h = 6 + h for h ≠ 0, which approaches 6.
**Hint 1:** What do you get when you expand (3 + h)² and subtract 9?
**Hint 2:** Try h = 0.1 and then h = 0.01. What do the two slopes have in common?
**Leak:** `\b6\b(?!\s*h)|\bsix\b`

## explain

**Ask:** Why can we not just set h = 0 in the fraction at the start?
**Answer:** At h = 0 the numerator and denominator are both 0, and 0/0 is undefined: two identical points do not fix a line. The limit asks about values near h = 0, not at it.
**Hint 1:** How many different points do you have when h = 0?
**Hint 2:** Write the top and the bottom of the fraction separately with h = 0. What do you have?
**Leak:** `0\s*/\s*0|undefined|divi\w+ by zero`

## transfer

**Ask:** Does f(x) = |x| have a derivative at x = 0? Justify it with slopes from both sides.
**Answer:** No. From the right the slope is +1, from the left it is −1. The one-sided limits differ, so the limit does not exist.
**Hint 1:** What is the slope between 0 and h when h is positive?
**Hint 2:** Now do the same with h = −0.1. Compare the two numbers.
**Leak:** `does(n't| not) (exist|have)|not differentiable|[-−–]\s*1\b`

## worked example with a gap

For f(x) = 5x at x = 2: [5(2 + h) − 10]/h = 5h/h = 5. Now do the same first line for your function. Which term does not cancel?

## misconceptions

- “The limit means putting h = 0.” Probe: What is the value of (2h + h²)/h when h is exactly 0?
- “The slope of the secant line is the derivative.” Probe: With h = 1 the slope was 3, and with h = 0.1 it was 2.1. Which of these is the slope at the point, if either?
