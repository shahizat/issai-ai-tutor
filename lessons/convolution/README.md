<!-- lesson
id: convolution
title: "Convolution: one small detector, everywhere"
courses: [CSCI 494, SCAI 305]
subskills: ["CNNs", "filtering and enhancement"]
aliases: ["convolution", "cnn", "kernel", "filter", "feature map", "edge detection", "weight sharing", "свёртка", "свертка", "сверточная сеть", "үйірткі"]
review: pending-faculty-review
-->

# Convolution: one small detector, everywhere

**Before you watch:** write down your own answer to the question in the first 20 seconds of the video. A wrong guess is useful, no guess is not.

[![Opening question of the video: Convolution: one small detector, everywhere](preview.gif)](https://shahizat.github.io/issai-ai-tutor/watch.html?v=convolution)

**[Watch the video with sound](https://shahizat.github.io/issai-ai-tutor/watch.html?v=convolution)** (about 70 seconds, with captions) · [download it](video.mp4?raw=true)

The moving picture above is only the opening question, without sound.

## Key idea

A small filter slides over the image. At each position you multiply pairs and add them up. The **same** weights are used everywhere, which gives you two things:

- few weights: 9 instead of 1225 in the video's example
- if the pattern shifts, the response shifts with it (*translation equivariance*)

Deep-learning libraries do not flip the filter first. Strictly speaking, that operation is *cross-correlation*, but everyone calls it convolution.

## Worked example

Filter with columns −1, 0, +1, on three patches:

| Patch | Left column | Right column | Sum |
|---|---|---|---|
| flat dark | 0 | 0 | 0 |
| edge | 0 | 3 × 1 | **3** |
| flat bright | 3 × (−1) | 3 × 1 | 0 |

A 7×7 image with a 3×3 filter, no padding and stride 1 gives a 5×5 output.

## Two traps

- “The filter responds to brightness.”
  Ask yourself: A flat bright patch is as bright as it gets. What was its output?
- “People design the filters in a CNN.”
  Ask yourself: How would the network find better values for these nine numbers?

## Try it

**Predict first:** The image goes from **bright to dark** this time. What will the output be at the edge?

```python
image = [[1, 1, 1, 0, 0, 0] for _ in range(5)]
filt = [[-1, 0, 1]] * 3

def convolve(img, f):
    k = len(f)
    return [[sum(img[r + i][c + j] * f[i][j] for i in range(k) for j in range(k))
             for c in range(len(img[0]) - k + 1)]
            for r in range(len(img) - k + 1)]

for row in convolve(image, filt):
    print(row)
```

Runs with plain Python 3, nothing to install.

**Then:** Change one number in the filter so that flat areas no longer give 0. Explain what you broke.

## Open question

Rotate the image by 90° so that the edge is horizontal, and keep the same filter. What is the output? What would you change to detect this edge?

Take your answer, and your reason, back to the tutor. The answer is not on this page on purpose.

<details>
<summary>Video transcript</summary>

This tiny image is dark on the left and bright on the right. Next to it is a filter with nine weights. Lay it on the image, multiply each pair, and add them up. What will it give on the flat dark area? And what about across the edge?

Slide it over every position. On the flat dark part, the sum is zero. As soon as the window touches the edge, the sum is three. We have built an edge detector.

Look at the three cases. Flat dark gives zero. Flat bright also gives zero, because the minus ones cancel the plus ones. Only the change from left to right gives a strong answer. In a trained network, nobody writes these weights. They are learned.

Why not connect everything to everything? For this image, that takes more than twelve hundred weights. The filter needs nine, because the same nine are reused at every position.

Your turn. Rotate the image, so the edge is now horizontal, and keep the same filter. What does the output look like? And what would you change in order to detect this edge?

</details>
