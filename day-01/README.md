# Day 1: Prime Check

Date: 2026-12-01

## What it does

`prime_check.py` checks whether an integer is prime.

## Approach

- Numbers below 2 are not prime.
- 2 and 3 are prime.
- Exclude multiples of 2 and 3 early.
- Then trial-divide by numbers of the form `6k ± 1` up to `sqrt(n)`.
  Every prime above 3 has that form, so this skips many unnecessary divisors
  while still testing every possible prime factor.

## Run

```bash
python3 day-01/prime_check.py
```

The script runs a small set of `assert` self-tests first, then prints
prime / not prime for a sample list of numbers.
