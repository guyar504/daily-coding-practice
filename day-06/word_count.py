"""Day 6: word frequency.

Count how often each word appears in a piece of text, using a plain
dictionary. Words are lowercased and stripped of surrounding
punctuation before counting.
"""

import string


def count_words(text: str) -> dict[str, int]:
    """Return a mapping from each word in text to its number of occurrences."""
    counts: dict[str, int] = {}
    for raw_word in text.split():
        word = raw_word.strip(string.punctuation).lower()
        if not word:
            continue
        counts[word] = counts.get(word, 0) + 1
    return counts


def most_common(counts: dict[str, int], n: int = 3) -> list[tuple[str, int]]:
    """Return the n most frequent (word, count) pairs, most frequent first."""
    return sorted(counts.items(), key=lambda item: (-item[1], item[0]))[:n]


def main() -> None:
    text = "The quick brown fox jumps over the lazy dog. The fox is quick."
    counts = count_words(text)
    print(f"counts: {counts}")
    print(f"most common: {most_common(counts)}")


if __name__ == "__main__":
    # Self-tests
    assert count_words("a a b") == {"a": 2, "b": 1}
    assert count_words("Hello, hello! HELLO?") == {"hello": 3}
    assert count_words("") == {}
    assert count_words("one two three") == {"one": 1, "two": 1, "three": 1}
    assert count_words("dog, dog. dog! cat") == {"dog": 3, "cat": 1}
    assert most_common({"a": 2, "b": 5, "c": 5}) == [("b", 5), ("c", 5), ("a", 2)]
    assert most_common({"a": 1}) == [("a", 1)]
    main()
