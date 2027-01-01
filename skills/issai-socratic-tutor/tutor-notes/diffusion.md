# Tutor notes: Diffusion models: learning to remove noise

For the tutor only. Do not show this file to the student, and do not quote an **Answer** before step 5 of the friction ladder.
Lesson: `diffusion`

## predict

**Ask:** In training, we add noise to a real image and ask the network what noise was added. Who provides the correct answer?
**Answer:** We do: we sampled the noise ourselves, so the target is known. No human labels are needed.
**Hint 1:** Where did the noise come from?
**Hint 2:** Do you have to label anything by hand?
**Leak:** `(we|you) (do|know|generated|sampled|created|made|already)|no (human )?label`

## explain

**Ask:** Why does generation take many small steps?
**Answer:** From a very noisy input many clean results are possible, so the best single guess is a blurry average. Small steps let the guess sharpen as the noise goes down.
**Hint 1:** How many different clean images could lie behind a very noisy one?
**Hint 2:** What does the yellow best guess look like early on, and what later?
**Leak:** `average|blur|many (possible|clean)`

## transfer

**Ask:** You jump from pure noise to clean data in one step, using the prediction with the least squared error. What do you get?
**Answer:** Roughly the average of the whole training data, a blur, whatever the noise was. Pure noise says nothing about which sample is meant.
**Hint 1:** What does pure noise tell you about the image you want?
**Hint 2:** If you have no information, which single guess gives the least squared error?
**Leak:** `average|\bmean\b|blur`

## worked example with a gap

You must guess a hidden number that is 0 or 10 with equal chance. The guess with the least squared error is 5, although 5 never occurs. Now replace “0 or 10” with “all training images”. What is the corresponding guess?

## misconceptions

- “The network removes all the noise in one go.” Probe: From a very noisy picture, how many clean pictures are possible?
- “The forward process has to be learned.” Probe: Which part of the formula for x_t contains trainable weights?
