# Day 7: Balanced Parentheses（括号匹配）

Date: 2026-12-07

## What it does

`balanced_parentheses.py` checks whether the brackets in a string
are correctly matched and properly nested. It supports `()`, `[]`
and `{}`; other characters are ignored.

## Approach

- Scan the string left to right, keeping a stack of opening brackets.
- On an opening bracket, push it onto the stack.
- On a closing bracket, the stack must be non-empty and its top
  must be the matching opening bracket; otherwise the string is
  unbalanced.
- At the end, the stack must be empty: every opener was closed,
  and no closer was left unmatched.

## Run

```bash
python3 day-07/balanced_parentheses.py
```

The script runs a small set of `assert` self-tests first, then prints
balanced / not balanced for a few sample strings.
