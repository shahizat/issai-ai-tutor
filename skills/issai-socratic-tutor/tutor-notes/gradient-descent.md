# Tutor notes: Gradient descent: choosing the step size

For the tutor only. Do not show this file to the student, and do not quote an **Answer** before step 5 of the friction ladder.
Lesson: `gradient-descent`

## predict

**Ask:** The loss is w², w = 1, and η = 0.25. What is w after one step?
**Answer:** 0.5. The slope is 2, so w = 1 − 0.25·2 = 0.5.
**Hint 1:** What is the slope of w² at w = 1?
**Hint 2:** Multiply that slope by the step size. How far do you move?
**Leak:** `0?\.5\b|\bhalf\b`

## explain

**Ask:** The loss grows at every step although the gradient is correct. What is the most likely cause, and why?
**Answer:** The step size is too large: each step jumps over the minimum and lands higher on the other side.
**Hint 1:** Is the direction wrong, or the distance?
**Hint 2:** Sketch a bowl. Where can you land if you step very far in the right direction?
**Leak:** `(step|learning rate|η|eta).*(too )?(large|big|high)|overshoot`

## transfer

**Ask:** For L = w1² + 10·w2², which direction limits the step size, and what happens in the other one?
**Answer:** The steep one, w2: it needs η < 0.1. With a step that small, w1 only shrinks by a factor of about 0.8 or more per step, so it moves slowly.
**Hint 1:** Find the slope in each direction. Which grows faster?
**Hint 2:** Work out the factor per step for w1 and for w2 separately.
**Leak:** `w_?2 (is|limits|needs)|\bthe steep|0\.1\b`

## worked example with a gap

For L = 3w² the slope is 6w, so each step multiplies w by (1 − 6η). That stays between −1 and 1 only if η < 1/3. Do the first step for your loss: what is the slope?

## misconceptions

- “Going downhill always lowers the loss.” Probe: At η = 1.1 we followed the slope and the loss went from 4 to 5.76. What went wrong?
- “The loss goes up, so the gradient must be wrong.” Probe: What would you change first to test that idea cheaply?
