<!-- lesson
id: pointers
title: "Pointers: why swap() does nothing"
courses: [CSCI 151]
subskills: ["pointers & memory management", "functions & decomposition"]
aliases: ["pointer", "pointers in c", "pass by value", "malloc", "address", "segmentation fault", "указатель", "көрсеткіш"]
review: pending-faculty-review
-->

# Pointers: why swap() does nothing

**Before you watch:** write down your own answer to the question in the first 20 seconds of the video. A wrong guess is useful, no guess is not.

[![Opening question of the video: Pointers: why swap() does nothing](preview.gif)](https://shahizat.github.io/issai-ai-tutor/watch.html?v=pointers)

**[Watch the video with sound](https://shahizat.github.io/issai-ai-tutor/watch.html?v=pointers)** (about 70 seconds, with captions) · [download it](video.mp4?raw=true)

The moving picture above is only the opening question, without sound.

## Key idea

C **copies** every argument into a new variable. Changing the copy never changes the original. If you pass an *address*, the address is copied too, but the copy still leads to the original variable.

| Written | Meaning |
|---|---|
| `&a` | the address of `a` |
| `int *p` | declares `p`, which holds the address of an `int` |
| `*p` | the value stored at that address |

## Worked example

```c
void swap(int *p, int *q) { int t = *p; *p = *q; *q = t; }

int a = 3, b = 7;
swap(&a, &b);     // a is 7, b is 3
```

`p` is a copy of the address of `a`. Writing to `*p` follows that address and changes `a`.

## Two traps

- “C passes pointers by reference.”
  Ask yourself: If you write p = NULL inside the function, what happens to the caller's pointer?
- “int *p and *p mean the same thing.”
  Ask yourself: One creates a variable and the other uses it. Which is which?

## Try it

**Predict first:** What will each of the two lines print?

```c
#include <stdio.h>

void add_one_copy(int x)     { x = x + 1; }
void add_one_address(int *p) { *p = *p + 1; }

int main(void) {
    int n = 5;
    add_one_copy(n);
    printf("after copy:    %d\n", n);
    add_one_address(&n);
    printf("after address: %d\n", n);
    return 0;
}
```

Save it as `lab.c`, then run `cc lab.c -o lab && ./lab`.

**Then:** Add `printf("%p\n", (void *)&x);` to the first function and print `&n` in `main`. Predict whether the addresses match.

## Open question

`void make(int *p) { p = malloc(sizeof(int)); }` is called as `int *r = NULL; make(r);`. What does `r` hold afterwards? How would you fix it?

Take your answer, and your reason, back to the tutor. The answer is not on this page on purpose.

<details>
<summary>Video transcript</summary>

Here is a swap function in C. It takes two integers and exchanges them. We start with a equal to three, and b equal to seven, and then we call it. What are a and b afterwards?

When you call a function, C copies the values. So x and y are new boxes in new places. The function swaps the copies perfectly, and then throws them away. The originals never changed.

Now pass the addresses instead. P holds the address of a. Q holds the address of b. Writing to star p follows the arrow, and changes a itself. Then star q changes b. This time the swap is real.

Three symbols to keep apart. Ampersand a is the address of a. Int star p declares a variable that holds an address. Star p, in use, is the value found there. C still passes a copy, but a copied address leads to the original.

Your turn. This function allocates memory and stores the address in p. After the call, what does r hold? And how would you fix it?

</details>
