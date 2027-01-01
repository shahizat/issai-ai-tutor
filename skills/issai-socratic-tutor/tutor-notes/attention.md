# Tutor notes: Attention: a weighted look at every word

For the tutor only. Do not show this file to the student, and do not quote an **Answer** before step 5 of the friction ladder.
Lesson: `attention`

## predict

**Ask:** Three words have exactly the same score. What weight does each get after softmax?
**Answer:** 1/3 each: equal scores give equal weights, and they add up to 1.
**Hint 1:** What must the three weights add up to?
**Hint 2:** Is there any reason for one word to get more than another?
**Leak:** `1\s*/\s*3|\bthird\b|0?\.33`

## explain

**Ask:** Why are the scores divided by √d before softmax?
**Answer:** Dot products of longer vectors tend to be larger. Large differences make softmax nearly one-hot, and gradients become tiny. Dividing by √d keeps the scale steady.
**Hint 1:** What happens to a typical dot product if the vectors have more entries?
**Hint 2:** Compare softmax of 2, 1, 0 with softmax of 20, 10, 0.
**Leak:** `one-hot|(large|big)\w* (score|dot|value|difference)|gradient`

## transfer

**Ask:** No positional information, and the words of the sentence are shuffled. Does the output for “it” change, and why?
**Answer:** No. The same scores and values are summed in a different order, and a sum does not depend on order. So the model needs position information to tell word orders apart.
**Hint 1:** Does the score between two words depend on where they stand?
**Hint 2:** The output is a sum. What happens to a sum if you reorder its terms?
**Leak:** `(does(n't| not)|not) change|same output|stays the same|\bno\b[,.:]`

## worked example with a gap

Scores 1 and 0: e¹ ≈ 2.72 and e⁰ = 1, total 3.72, so the weights are 2.72/3.72 ≈ 0.73 and ?. Fill in the gap, then follow the same steps for your scores.

## misconceptions

- “Attention picks one word.” Probe: The weights were 0.67, 0.24 and 0.09. What happened to the other two words?
- “Attention weights explain why the model answered.” Probe: What else happens to the information between this layer and the answer?
