<!-- lesson
id: attention
title: "Attention: a weighted look at every word"
courses: [CSCI 494, CSCI 393, CSCI 496]
subskills: ["attention & Transformers", "attention & the transformer family (BERT/GPT)", "transformers for language"]
aliases: ["attention", "self-attention", "transformer", "query key value", "qkv", "softmax", "positional encoding", "внимание", "трансформер", "механизм внимания", "назар механизмі"]
review: pending-faculty-review
-->

# Attention: a weighted look at every word

**Before you watch:** write down your own answer to the question in the first 20 seconds of the video. A wrong guess is useful, no guess is not.

[![Opening question of the video: Attention: a weighted look at every word](preview.gif)](https://shahizat.github.io/issai-ai-tutor/watch.html?v=attention)

**[Watch the video with sound](https://shahizat.github.io/issai-ai-tutor/watch.html?v=attention)** (about 74 seconds, with captions) · [download it](video.mp4?raw=true)

The moving picture above is only the opening question, without sound.

## Key idea

Each word asks a question (**query**), and every word offers a match (**key**) and some content (**value**). The dot product of a query and a key is a score. Softmax turns the scores into weights that add up to 1. The output is the weighted mix of values:

$$\mathrm{softmax}\!\left(\frac{QK^T}{\sqrt{d_k}}\right)V$$

Dividing by $\sqrt{d_k}$ keeps scores from growing with the number of entries $d_k$. Without it, softmax tends to give almost everything to one word.

## Worked example

Made-up scores for “it”: cat 2, rug 1, hungry 0.

1. $e^2\approx 7.39,\ e^1\approx 2.72,\ e^0=1$, total $\approx 11.11$
2. Weights: 0.67, 0.24, 0.09
3. Output: $0.67\,V_{cat}+0.24\,V_{rug}+0.09\,V_{hungry}$

Real models use many heads and learned vectors, and their weights are often harder to interpret than this.

## Two traps

- “Attention picks one word.”
  Ask yourself: The weights were 0.67, 0.24 and 0.09. What happened to the other two words?
- “Attention weights explain why the model answered.”
  Ask yourself: What else happens to the information between this layer and the answer?

## Try it

**Predict first:** What happens to the weights if you add 100 to **every** score? And if you multiply every score by 5?

```python
import math

def softmax(scores):
    top = max(scores)
    e = [math.exp(s - top) for s in scores]
    return [round(x / sum(e), 3) for x in e]

scores = [2, 1, 0]                     # cat, rug, hungry
print("original  ", softmax(scores))
print("plus 100  ", softmax([s + 100 for s in scores]))
print("times 5   ", softmax([s * 5 for s in scores]))
```

Runs with plain Python 3, nothing to install.

**Then:** Explain in one sentence why one of these changes did nothing.

## Open question

Remove all position information and shuffle the sentence. Every word keeps its own vectors. Does the output for “it” change? What does that tell you about positions?

Take your answer, and your reason, back to the tutor. The answer is not on this page on purpose.

<details>
<summary>Video transcript</summary>

The cat left the rug because it was hungry. You know what it refers to. A model has to work that out with arithmetic. To represent the word it, which other words should it look at the most?

Attention gives each word three vectors. The query says what this word is looking for. The key says what a word offers. The value is what it passes on. Compare one query with every key, and the dot product becomes a score.

Say the scores are two, one, and zero. These are made-up numbers. Softmax turns them into positive weights that add up to one. The output is the weighted mix of values, so here it is mostly cat.

Now change the scale. Equal scores give an even average. Multiply the scores by ten, and almost everything goes to one word. Vectors with many entries tend to produce large scores, so the formula divides by the square root of the number of entries.

Your turn. Remove all position information, and shuffle the sentence. Every word keeps its own vectors. Does the output for it change? And what does that tell you about why transformers need positions?

</details>
