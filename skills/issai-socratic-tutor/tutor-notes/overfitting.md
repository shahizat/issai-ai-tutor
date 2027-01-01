# Tutor notes: Overfitting: when zero error is bad news

For the tutor only. Do not show this file to the student, and do not quote an **Answer** before step 5 of the friction ladder.
Lesson: `overfitting`

## predict

**Ask:** Model A: training error 0.02, validation error 0.40. Model B: 0.15 and 0.18. Which do you deploy?
**Answer:** Model B: its validation error is much lower. A's large gap shows that it fits noise.
**Hint 1:** Which of the two numbers is about data the model has not seen?
**Hint 2:** Compare the gap between the two errors for each model.
**Leak:** `^(model )?b\b|(choose|pick|deploy) (model )?b\b|model b (is|has|wins)`

## explain

**Ask:** How can a model with zero training error be worse than one with some training error?
**Answer:** It may have fitted the random noise in the training points. That noise does not repeat in new data, so its predictions there are off.
**Hint 1:** What is in the training points besides the real pattern?
**Hint 2:** If you measured the same points again, would you get exactly the same values?
**Leak:** `noise|memori[sz]`

## transfer

**Ask:** You keep a degree-9 polynomial but train on 200 noisy points instead of 10. What happens to the training error and to the error on new data?
**Answer:** Training error rises from zero towards the noise level, as it cannot pass through all points. Error on new data falls towards the same level, so the gap closes.
**Hint 1:** Can ten coefficients pass through 200 noisy points?
**Hint 2:** If it cannot chase each point, what will the curve follow instead?
**Leak:** `training error (rises|goes up|increases)|gap (closes|shrinks|narrows)`

## worked example with a gap

A line has 2 coefficients. Through 2 points it always has zero error; through 20 noisy points it cannot hit them all, so the training error is above zero. Now count coefficients and points in your case.

## misconceptions

- “Lower training error means a better model.” Probe: Degree 9 had zero training error. Where did it lose?
- “I can pick the model that scores best on the test set.” Probe: After you have used the test set to choose, what does its score still tell you?
