<!-- lesson
id: diffusion
title: "Diffusion models: learning to remove noise"
courses: [CSCI 496]
subskills: ["diffusion models", "loss functions for generation"]
aliases: ["diffusion", "ddpm", "denoising", "noise schedule", "image generation", "диффузионная модель", "диффузия", "диффузиялық модель"]
review: pending-faculty-review
-->

# Diffusion models: learning to remove noise

**Before you watch:** write down your own answer to the question in the first 20 seconds of the video. A wrong guess is useful, no guess is not.

[![Opening question of the video: Diffusion models: learning to remove noise](preview.gif)](https://shahizat.github.io/issai-ai-tutor/watch.html?v=diffusion)

**[Watch the video with sound](https://shahizat.github.io/issai-ai-tutor/watch.html?v=diffusion)** (about 68 seconds, with captions) · [download it](video.mp4?raw=true)

The moving picture above is only the opening question, without sound.

## Key idea

**Forward:** mix data with noise, more and more, until only noise is left:

$$x_t=\sqrt{\bar\alpha_t}\,x_0+\sqrt{1-\bar\alpha_t}\,\varepsilon$$

**Training:** you created $\varepsilon$ yourself, so you know the right answer. The network learns to predict it, which is ordinary regression.

**Generation:** start from pure noise, estimate the noise, remove a little, and repeat.

## Worked example

Take one data value $x_0=2$, noise $\varepsilon=-1$ and $\bar\alpha=0.64$:

1. $x_t=0.8\times 2+0.6\times(-1)=1.0$
2. The network sees 1.0 and the step number, and should answer −1.
3. If it does, we recover $x_0=(1.0-0.6\times(-1))/0.8=2$.

The animation uses an exact formula in place of a trained network, so it reproduces its own points. A trained network has to generalise.

## Two traps

- “The network removes all the noise in one go.”
  Ask yourself: From a very noisy picture, how many clean pictures are possible?
- “The forward process has to be learned.”
  Ask yourself: Which part of the formula for x_t contains trainable weights?

## Try it

**Predict first:** The data is either −1 or +1, each half of the time. You see the noisy value `x = 0.3`. Is the best guess closer to 1 when there is little noise, or a lot?

```python
import math

def best_guess(x, a):
    # average of the two possible clean values, weighted by how well each explains x
    fit = [math.exp(-(x - math.sqrt(a) * c) ** 2 / (2 * (1 - a))) for c in (-1, 1)]
    return (fit[1] - fit[0]) / sum(fit)

for a in (0.9, 0.5, 0.1, 0.01):
    print("signal share", a, "-> best guess", round(best_guess(0.3, a), 3))
```

Runs with plain Python 3, nothing to install.

**Then:** No data point is ever 0.3 or 0.1. So what does a best guess like that mean?

## Open question

Skip the small steps, and jump from pure noise to clean data at once with that best guess. What would the result look like, and why?

Take your answer, and your reason, back to the tutor. The answer is not on this page on purpose.

<details>
<summary>Video transcript</summary>

Here is some structured data: points on a spiral. Add a little random noise, again and again, until nothing is left of it. Destroying structure is easy. But how could a network learn to run this backwards?

Here is the trick. Take real data, and add noise that you generated yourself. Ask the network to guess which noise was added. Because you made the noise, you always know the right answer. Training is ordinary regression.

To generate, start from pure noise. Estimate the noise, remove a small part of it, and repeat. The structure appears gradually. No single step has to do anything difficult.

Why so many steps? Look at the best guess at each stage. When the input is very noisy, many clean answers are possible, so the best guess is a blur near the middle. As the noise drops, the guess sharpens.

Your turn. Suppose we skip the small steps, and jump from pure noise to clean data at once, using that best guess. What would the result look like, and why?

</details>
