# Day 10: Anagram Check（字母异位词判断）

Date: 2026-12-10

## What it does

`anagram_check.py` checks whether two strings are anagrams of each
other: same letters, same frequencies, ignoring case and spaces.
For example, "listen" and "silent" are anagrams.

## Approach

- Normalize each string: lowercase it and drop spaces.
- Count letter frequencies with `collections.Counter`.
- The strings are anagrams exactly when the two counters are equal.
- This runs in O(n) time, where n is the total length of the
  strings, instead of sorting both (O(n log n)).

## Run

```bash
python3 day-10/anagram_check.py
```

The script runs a small set of `assert` self-tests first, then prints
whether a few sample word pairs are anagrams.
