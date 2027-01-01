# Tutor notes: Bayes' rule: why base rates matter

For the tutor only. Do not show this file to the student, and do not quote an **Answer** before step 5 of the friction ladder.
Lesson: `bayes-rule`

## predict

**Ask:** 1000 emails, 100 are spam. A filter flags 80% of spam and 10% of normal mail. An email is flagged. Roughly how likely is it to be spam?
**Answer:** 80 spam and 90 normal emails are flagged, so 80/170 ≈ 47%.
**Hint 1:** How many emails in each group get flagged? Count, do not use percentages.
**Hint 2:** You have the flagged spam and the flagged normal mail. Which group is larger?
**Leak:** `\b4[67]\b|80\s*/\s*170|\bhalf\b`

## explain

**Ask:** Why can a test that catches 90% of ill people still be wrong for most people who test positive?
**Answer:** When the condition is rare, the healthy group is much larger, so even a small false-alarm rate produces more positives than the ill group does.
**Hint 1:** Who else, apart from ill people, gets a positive result?
**Hint 2:** Compare 90% of 10 people with 9% of 990 people.
**Leak:** `(healthy|false).*(more|larger|outnumber|bigger)|rare`

## transfer

**Ask:** After one positive test the chance of illness was about 9%. A second independent test is also positive. About what is it now?
**Answer:** About 50%. The new prior is about 9.2%. Out of 1000 such people 92 are ill (83 positive) and 908 healthy (82 positive), so about 83/165.
**Hint 1:** What is your probability just before the second test? Is it still 1%?
**Hint 2:** Take 1000 people who have already tested positive once. How many are ill, and how many test positive again?
**Leak:** `\b(49|50|51)\s*%?|\bhalf\b|83\s*/\s*165`

## worked example with a gap

200 bags, 5% contain a banned item (10). The scanner beeps for 8 of those 10, and for 19 of the other 190. So P(item | beep) = 8/(8 + ?). Fill in the gap, then build the same fraction for your question.

## misconceptions

- “The test is 90% accurate, so I am 90% likely to be ill.” Probe: 90% of which group? Say the group out loud.
- “A positive result tells me nothing, then.” Probe: What was the chance before the test, and what is it after?
