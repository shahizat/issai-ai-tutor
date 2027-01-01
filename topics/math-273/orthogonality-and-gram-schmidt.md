# Orthogonality and Gram-Schmidt

MATH 273 Linear Algebra with Applications · [all topics](README.md)

**Answer this first, in your own words:** Two vectors point in almost the same direction. How can you get two perpendicular vectors that span the same plane?

**[Watch the short video](https://shahizat.github.io/issai-ai-tutor/watch.html?v=math-273/orthogonality-and-gram-schmidt)** (with sound and captions) · [download](https://github.com/shahizat/issai-ai-tutor/releases/download/videos-v1/math-273--orthogonality-and-gram-schmidt.mp4)

See the steps: [Gram-Schmidt with three vectors](worked-gram-schmidt-with-three-vectors.md)

<details>
<summary>I have an answer, or I am stuck: show one hint</summary>

Split the second vector into a part along the first and a rest. Which part do you keep?

</details>

<details>
<summary>I have written my answer: show the key idea and an example</summary>

**Key idea.** The dot product measures how much two vectors share a direction. Gram-Schmidt removes the shared part, one vector at a time.

$$w=v-\frac{v\cdot u}{u\cdot u}\,u$$

**Example.** Take u = (1, 0) and v = (3, 2). The part of v along u is (3, 0). The rest, (0, 2), is perpendicular to u.

Compare this with your answer. Which part did you have, and which part was missing or different?

</details>

## Do you agree?

Someone says: “Perpendicular vectors must have length 1.” Say where this goes wrong.

## Open question

What does Gram-Schmidt produce if the second vector is a multiple of the first?

Take your answer, and your reason, back to the tutor.

<sub>AI-drafted. Waiting for faculty review. Source: `content/math-273.txt`</sub>
