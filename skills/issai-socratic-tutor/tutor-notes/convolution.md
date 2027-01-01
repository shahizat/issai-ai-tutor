# Tutor notes: Convolution: one small detector, everywhere

For the tutor only. Do not show this file to the student, and do not quote an **Answer** before step 5 of the friction ladder.
Lesson: `convolution`

## predict

**Ask:** The filter has columns −1, 0, 1. It sits on a patch where every pixel is 5. What is the output?
**Answer:** 0: the left column gives −15 and the right column +15.
**Hint 1:** Add up the left column first, then the right one.
**Hint 2:** What is the sum of all nine weights?
**Leak:** `(output|result|sum|it) (is|equals) (0|zero)|^0\b|cancel`

## explain

**Ask:** Why does a convolutional layer need far fewer weights than a fully connected one?
**Answer:** The filter is small, so each output looks at a small patch, and the same weights are reused at every position.
**Hint 1:** How many different filters are used while it slides over the image?
**Hint 2:** Does the filter get new weights when it moves one pixel?
**Leak:** `same weights|re-?us|shar(e|ed|ing)`

## transfer

**Ask:** The image is rotated so that the edge is horizontal: dark on top, bright below. The filter still has columns −1, 0, 1. What is the output, and how do you detect this edge?
**Answer:** 0 everywhere: within a row, left and right are equal and cancel. Transpose the filter so that its rows are −1, 0, 1.
**Hint 1:** Within one row of the patch, how do the left and right pixels compare?
**Hint 2:** The filter measures change from left to right. In which direction does the image change now?
**Leak:** `0 everywhere|all zero|transpos|rotate the filter|rows? (of|are) [-−–]1`

## worked example with a gap

A one-row filter [−1, 1] on the row 2, 2, 7 gives −2 + 2 = 0 and then −2 + 7 = 5. It answers only where neighbours differ. Do the same with the first row of your patch. What do you get?

## misconceptions

- “The filter responds to brightness.” Probe: A flat bright patch is as bright as it gets. What was its output?
- “People design the filters in a CNN.” Probe: How would the network find better values for these nine numbers?
