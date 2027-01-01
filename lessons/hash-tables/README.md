<!-- lesson
id: hash-tables
title: "Hash tables: when O(1) breaks"
courses: [CSCI 152, CSCI 270]
subskills: ["hash tables", "complexity & scalability analysis", "hashing"]
aliases: ["hash table", "hash map", "hashing", "collision", "load factor", "dictionary", "хеш-таблица", "хеш таблица", "хеш-кесте"]
review: pending-faculty-review
-->

# Hash tables: when O(1) breaks

**Before you watch:** write down your own answer to the question in the first 20 seconds of the video. A wrong guess is useful, no guess is not.

[![Opening question of the video: Hash tables: when O(1) breaks](preview.gif)](https://shahizat.github.io/issai-ai-tutor/watch.html?v=hash-tables)

**[Watch the video with sound](https://shahizat.github.io/issai-ai-tutor/watch.html?v=hash-tables)** (about 65 seconds, with captions) · [download it](video.mp4?raw=true)

The moving picture above is only the opening question, without sound.

## Key idea

A hash table turns a key into a bucket number. Lookup is fast **on average**, and only under two conditions:

1. the hash function spreads the keys you really have, and
2. the **load factor** $\alpha=n/m$ (keys per bucket) stays small, because the table grows when it fills.

If all keys land in one bucket, lookup becomes a walk along a list: $O(n)$.

## Worked example

Keys 16, 24, 32, 40 with `key % 8`: every remainder is 0, so all four share bucket 0.

With `key % 7` the buckets are 2, 3, 4, 5: no collisions. The data is the same; only the rule changed.

## Two traps

- “Hash tables are always O(1).”
  Ask yourself: What happens if every key hashes to the same bucket?
- “A good hash function means no collisions.”
  Ask yourself: You have 10 keys and 8 buckets. What must happen?

## Try it

**Predict first:** 100 keys that are all multiples of 4. Which has the longer worst chain: 16 buckets or 17?

```python
def longest_chain(keys, buckets):
    counts = [0] * buckets
    for k in keys:
        counts[k % buckets] += 1
    return max(counts), counts.count(0)

keys = [4 * i for i in range(100)]
for m in (16, 17):
    longest, empty = longest_chain(keys, m)
    print(m, "buckets: longest chain", longest, "| empty buckets", empty)
```

Runs with plain Python 3, nothing to install.

**Then:** Replace the keys with `range(100)`. Predict whether 16 and 17 still differ.

## Open question

1000 keys, 8 buckets, a perfectly even hash, no resizing. How long is each chain? Resizing moves every key, so why is it still worth it?

Take your answer, and your reason, back to the tutor. The answer is not on this page on purpose.

<details>
<summary>Video transcript</summary>

People say that hash tables have O(1) lookup. Let us break one. Eight buckets, and a simple rule: take the key modulo eight. Here are four keys. Where will they land?

Every one of them lands in bucket zero, because they are all multiples of eight. Our table has become a linked list. To find the last key, you walk past all the others.

The data did not change, but let us change the rule to modulo seven. Now each key gets its own bucket. A good hash function spreads the patterns that real data contains.

Spreading is not enough. With a fixed number of buckets, chains grow as you add keys. The load factor is keys divided by buckets. Good tables grow when it gets too high, which keeps chains short.

Your turn. A thousand keys, eight buckets, a perfectly even hash, and no resizing. How long is each chain? And resizing means moving every key. So why is it still worth it?

</details>
