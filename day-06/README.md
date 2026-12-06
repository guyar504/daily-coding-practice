# Day 6: Word Frequency（词频统计）

Date: 2026-12-06

## What it does

`word_count.py` counts how often each word appears in a piece of text,
using a plain Python dictionary, and can report the most frequent words.

## Approach

- Split the text on whitespace with `str.split()`.
- Clean each token: strip surrounding punctuation with
  `string.punctuation` and lowercase it, so `Hello,`, `hello!`
  and `HELLO?` all count as the same word `hello`.
- Skip empty tokens, then tally with `counts[word] = counts.get(word, 0) + 1`.
- `most_common` sorts the dictionary items by count descending
  (ties broken alphabetically) and returns the top `n`.

## Run

```bash
python3 day-06/word_count.py
```

The script runs a small set of `assert` self-tests first, then prints
the word counts and the most common words for a sample sentence.
