# Tutor notes: Hash tables: when O(1) breaks

For the tutor only. Do not show this file to the student, and do not quote an **Answer** before step 5 of the friction ladder.
Lesson: `hash-tables`

## predict

**Ask:** Keys 10, 20, 30, 40 go into a table with 10 buckets using key % 10. How many buckets are used?
**Answer:** One: every key has remainder 0, so they all land in bucket 0.
**Hint 1:** Work out the remainder for each key.
**Hint 2:** What do the last digits of these keys have in common?
**Leak:** `\bone\b|\b1 bucket|bucket 0|all (four )?(land|go|collide)`

## explain

**Ask:** What has to be true for lookup in a hash table to take constant time on average?
**Answer:** The hash must spread keys evenly and the load factor must stay bounded, for example by resizing, so chains stay short.
**Hint 1:** What is the work you do after you find the right bucket?
**Hint 2:** Keep adding keys without adding buckets. What grows?
**Leak:** `(even|spread|uniform).*(load|resiz|grow|bound)|load factor`

## transfer

**Ask:** 1000 keys, 8 buckets, a perfectly even hash and no resizing. How long is each chain, and why is resizing worth its cost?
**Answer:** 125 per chain. Resizing costs O(n) but happens rarely if the size doubles each time, so the cost per insert averages out to a constant (amortized O(1)).
**Hint 1:** Divide the keys among the buckets.
**Hint 2:** If the table doubles each time, how many inserts pass before the next resize?
**Leak:** `\b125\b|amorti[sz]`

## worked example with a gap

60 keys, 20 buckets, evenly spread: 60/20 = 3 keys per chain. Double to 40 buckets and it becomes 60/40 = ?. Now use the same division for your numbers.

## misconceptions

- “Hash tables are always O(1).” Probe: What happens if every key hashes to the same bucket?
- “A good hash function means no collisions.” Probe: You have 10 keys and 8 buckets. What must happen?
