<!-- lesson
id: bayes-rule
title: "Bayes' rule: why base rates matter"
courses: [MATH 321, CSCI 390]
subskills: ["conditional probability & Bayes", "Bayesian networks & reasoning"]
aliases: ["bayes", "conditional probability", "base rate", "posterior", "prior", "байес", "условная вероятность", "шартты ықтималдық"]
review: pending-faculty-review
-->

# Bayes' rule: why base rates matter

**Before you watch:** write down your own answer to the question in the first 20 seconds of the video. A wrong guess is useful, no guess is not.

[![Opening question of the video: Bayes' rule: why base rates matter](preview.gif)](https://shahizat.github.io/issai-ai-tutor/watch.html?v=bayes-rule)

**[Watch the video with sound](https://shahizat.github.io/issai-ai-tutor/watch.html?v=bayes-rule)** (about 65 seconds, with captions) · [download it](video.mp4?raw=true)

The moving picture above is only the opening question, without sound.

## Key idea

A positive test can come from two groups: ill people, and healthy people with a false alarm. Bayes' rule compares the sizes of these groups:

$$P(\text{ill}\mid +)=\frac{P(+\mid \text{ill})\,P(\text{ill})}{P(+)}$$

If the condition is rare, the healthy group is so large that its false alarms can outnumber the true positives.

## Worked example

1000 people, 1% ill, the test catches 90% of ill people and gives a false alarm for 9% of healthy people.

1. Ill and positive: $0.9\times 10=9$
2. Healthy and positive: $0.09\times 990\approx 89$
3. $P(\text{ill}\mid +)\approx 9/98\approx 9\%$

## Two traps

- “The test is 90% accurate, so I am 90% likely to be ill.”
  Ask yourself: 90% of which group? Say the group out loud.
- “A positive result tells me nothing, then.”
  Ask yourself: What was the chance before the test, and what is it after?

## Try it

**Predict first:** Same test, but now 20% of people are ill. Will the answer be closer to 20%, 50% or 90%?

```python
import random
random.seed(1)

def share_ill_among_positives(base_rate, n=200_000):
    ill_pos = pos = 0
    for _ in range(n):
        ill = random.random() < base_rate
        positive = random.random() < (0.90 if ill else 0.09)
        pos += positive
        ill_pos += positive and ill
    return ill_pos / pos

for base in (0.01, 0.20):
    print(base, round(share_ill_among_positives(base), 3))
```

Runs with plain Python 3, nothing to install.

**Then:** Which change helps more at a base rate of 1%: catching 99% instead of 90%, or cutting false alarms from 9% to 1%? Predict, then test it.

## Open question

You take a second, independent test, and it is also positive. What is your starting probability this time? Estimate before you calculate.

Take your answer, and your reason, back to the tutor. The answer is not on this page on purpose.

<details>
<summary>Video transcript</summary>

Picture a thousand people. Ten of them are ill. A test catches ninety percent of ill people, but it also gives a false alarm for nine percent of healthy people. You test positive. How likely is it that you are ill?

Count heads. Of the ten ill people, nine test positive. Of the nine hundred and ninety healthy people, nine percent is about eighty-nine. They test positive too.

You are somewhere among these ninety-eight positives. Only nine of them are ill. Nine out of ninety-eight is about nine percent. Far below ninety.

Bayes' rule is that same head count, written as a formula. The common mistake is to swap the two sides. The chance of a positive given illness is not the chance of illness given a positive.

Your turn. You take a second, independent test, and it is positive again. What is your starting probability this time? Estimate the new answer before you calculate it.

</details>
