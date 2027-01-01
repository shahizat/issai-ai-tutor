<!-- lesson
id: derivative-limit
title: "The derivative as a limit"
courses: [MATH 161]
subskills: ["limits & continuity", "differentiation rules"]
aliases: ["derivative", "limit definition", "tangent slope", "difference quotient", "производная", "предел", "туынды", "шек"]
review: pending-faculty-review
-->

# The derivative as a limit

**Before you watch:** write down your own answer to the question in the first 20 seconds of the video. A wrong guess is useful, no guess is not.

[![Opening question of the video: The derivative as a limit](preview.gif)](https://shahizat.github.io/issai-ai-tutor/watch.html?v=derivative-limit)

**[Watch the video with sound](https://shahizat.github.io/issai-ai-tutor/watch.html?v=derivative-limit)** (about 62 seconds, with captions) · [download it](video.mp4?raw=true)

The moving picture above is only the opening question, without sound.

## Key idea

The slope between two points on a curve is an average. The derivative is the number that this slope **approaches** as the gap $h$ shrinks:

$$f'(a)=\lim_{h\to 0}\frac{f(a+h)-f(a)}{h}$$

You may not put $h=0$ into the fraction, because $0/0$ has no value. You simplify while $h\neq 0$, and only then ask where the result is heading.

## Worked example

For $f(x)=x^2$ at $a=1$:

1. $\dfrac{(1+h)^2-1}{h}=\dfrac{2h+h^2}{h}$
2. Because $h\neq 0$, divide: $2+h$
3. As $h\to 0$, this gets as close to $2$ as you like. So $f'(1)=2$.

## Two traps

- “The limit means putting h = 0.”
  Ask yourself: What is the value of (2h + h²)/h when h is exactly 0?
- “The slope of the secant line is the derivative.”
  Ask yourself: With h = 1 the slope was 3, and with h = 0.1 it was 2.1. Which of these is the slope at the point, if either?

## Try it

**Predict first:** At $h=0.1$, $0.01$, $0.001$, how far is each slope from 2? Write down the pattern first.

```python
def f(x):
    return x * x

a = 1
for h in (1, 0.1, 0.01, 0.001):
    slope = (f(a + h) - f(a)) / h
    print(h, round(slope, 6), "error", round(slope - 2, 6))
```

Runs with plain Python 3, nothing to install.

**Then:** Change `f` to `x ** 3`. Predict the limit at `a = 1` before you run it.

## Open question

Take $f(x)=|x|$ at $x=0$. What slope do you get from the left, and what from the right? What does that say about the derivative there?

Take your answer, and your reason, back to the tutor. The answer is not on this page on purpose.

<details>
<summary>Video transcript</summary>

Here is the curve x². Take two points on it: one at x equals one, and one a gap h further along. With a gap of one, the line between them has slope three.

Now shrink the gap. Half gives two point five. One tenth gives two point one. Before we go on: what number is the slope heading toward?

It is tempting to just set the gap to zero. But then both points are the same point, and the formula says 0/0. That is not a slope.

So simplify first, while h is not zero. The top becomes two h plus h squared. Divide by h, and you get 2 + h. As h shrinks, that gets as close to two as you like. That limit is the derivative.

Your turn. Look at |x|, at zero. Slide in from the left, then from the right. Do the two slopes agree? And what does that tell you about the derivative there?

</details>
