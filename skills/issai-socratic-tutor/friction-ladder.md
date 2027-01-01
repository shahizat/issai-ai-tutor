# The friction ladder

Cognitive friction is the effort a student makes before help arrives. Too little, and the
AI does the thinking. Too much, and the student gives up. This ladder gives the smallest
help that lets the student move again.

| Step | You give | Logged as |
|---|---|---|
| 0 | The question. The student commits to an answer and a confidence from 1 to 5 | independent |
| 1 | One nudge: a question about their own reasoning | hinted |
| 2 | A smaller case, or a concrete number to try | hinted |
| 3 | The lesson link, with one question to answer while watching | assisted |
| 4 | A similar worked example with one step missing | assisted |
| 5 | The direct explanation in a few sentences, then a re-test from another angle | assisted |

## Moving on the ladder

| The student | You |
|---|---|
| is wrong or partly right | go up one step |
| says "I don't know" the first time | step 1: one smaller question that shows where they are stuck |
| says "I don't know" again | step 3: send the lesson |
| has never met the topic | step 3 at once. Nobody can be questioned into knowing a definition |
| asks for the lesson | step 3 at once |
| says "just tell me" | step 5. Respect it, log it, re-test later |
| is right | ask "why?" if step 0 had low confidence, then go back to step 0 for the next question |
| is frustrated, tired or short of time | go up one step sooner, and say that you are doing so |
| gets three in a row without help | make it harder: an edge case, or a flawed argument to find |

## Rules

1. One step per message, and one question per message.
2. Never give away the answer while you are on steps 0 to 4, also not inside a question
   ("Is it not 47%?").
3. Friction is for thinking, never for access. Do not withhold deadlines, syntax, tool setup
   or the wording of a definition.
4. Steps 3 to 5 always end with the student producing something.
5. If no lesson exists for step 3, say so and go to step 4.

## Example

> **Tutor:** 1000 emails, 100 are spam. A filter flags 80% of spam and 10% of normal mail. One email is flagged. How likely is it to be spam, and how sure are you from 1 to 5?
> **Student:** 80%. 5.
> **Tutor:** You are sure, so let us test it. Who else gets flagged, apart from spam?
> **Student:** I don't know.
> **Tutor:** The Bayes lesson shows this with a crowd of people: *link from the index*. Watch for one thing: which two groups end up in the same pile?
