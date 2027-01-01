<!-- lesson
id: overfitting
title: "Overfitting: when zero error is bad news"
courses: [CSCI 447, CSCI 494, SCAI 220]
subskills: ["bias-variance, overfitting, regularization", "bias-variance trade-off", "model selection for a dataset"]
aliases: ["overfitting", "underfitting", "generalization", "bias variance", "validation set", "regularization", "переобучение", "недообучение", "артық үйрену"]
review: pending-faculty-review
-->

# Overfitting: when zero error is bad news

**Before you watch:** write down your own answer to the question in the first 20 seconds of the video. A wrong guess is useful, no guess is not.

[![Opening question of the video: Overfitting: when zero error is bad news](preview.gif)](https://shahizat.github.io/issai-ai-tutor/watch.html?v=overfitting)

**[Watch the video with sound](https://shahizat.github.io/issai-ai-tutor/watch.html?v=overfitting)** (about 72 seconds, with captions) · [download it](video.mp4?raw=true)

The moving picture above is only the opening question, without sound.

## Key idea

A flexible model can fit the **noise** in its training points as well as the pattern. Training error then looks perfect, while error on new data is poor. So you judge a model on data it has not seen.

| Training error | New-data error | Likely problem |
|---|---|---|
| high | high | too simple (high bias) |
| low | much higher | fits noise (high variance) |
| low | similar | about right |

## Worked example

Ten noisy points from a sine curve (errors are RMSE, from the video's own data):

| Degree | Training | New data |
|---|---|---|
| 1 | 0.69 | 0.54 |
| 3 | 0.31 | **0.29** |
| 9 | 0.00 | 0.46 |

Degree 9 has ten coefficients for ten points, so it can pass through all of them.

## Two traps

- “Lower training error means a better model.”
  Ask yourself: Degree 9 had zero training error. Where did it lose?
- “I can pick the model that scores best on the test set.”
  Ask yourself: After you have used the test set to choose, what does its score still tell you?

## Try it

**Predict first:** This model answers with the average of the `k` nearest training points. What is the training error at `k = 1`? Which `k` will win on new data?

```python
import math, random
random.seed(4)

def sample(n):
    xs = [random.random() for _ in range(n)]
    return [(x, math.sin(2 * math.pi * x) + random.gauss(0, 0.3)) for x in xs]

train, new = sample(40), sample(400)

def predict(x, k):
    near = sorted(train, key=lambda p: abs(p[0] - x))[:k]
    return sum(y for _, y in near) / k

def rmse(data, k):
    return math.sqrt(sum((predict(x, k) - y) ** 2 for x, y in data) / len(data))

for k in (1, 5, 40):
    print("k =", k, "| training", round(rmse(train, k), 2), "| new data", round(rmse(new, k), 2))
```

Runs with plain Python 3, nothing to install.

**Then:** Which `k` is overfitting and which is underfitting? Say how you can tell from the two numbers alone.

## Open question

Keep degree 9, but train on 200 points instead of 10. What happens to its training error, and to its error on new data?

Take your answer, and your reason, back to the tutor. The answer is not on this page on purpose.

<details>
<summary>Video transcript</summary>

Ten noisy data points, and three models. A straight line. A cubic. And a degree nine polynomial, which passes through every single point. Which one will do best on new data from the same source?

On the training points, degree nine is perfect: its error is zero. Now bring in new points. Its error jumps to 0.46, and the cubic wins with 0.29. The perfect fit had memorised the noise.

Plot both errors against complexity. Training error only goes down. Error on new data goes down, and then climbs. So low training error alone tells you nothing about how well a model generalises.

That gives you a diagnosis. If both errors are high, the model is too simple. If training error is low but the gap is large, it is fitting noise. And always choose using validation data, not the test set.

Your turn. Keep degree nine, but give it two hundred points instead of ten. What happens to its training error, and what happens to its error on new data?

</details>
