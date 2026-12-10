"""Day 10: anagram check.

Two strings are anagrams if they contain the same letters with the
same frequencies, ignoring case and spaces.
"""

from collections import Counter


def _normalize(text: str) -> str:
    """Lowercase the string and drop spaces."""
    return "".join(char.lower() for char in text if not char.isspace())


def is_anagram(first: str, second: str) -> bool:
    """Return True if the two strings are anagrams of each other."""
    return Counter(_normalize(first)) == Counter(_normalize(second))


def main() -> None:
    for first, second in [
        ("listen", "silent"),
        ("hello", "world"),
        ("Astronomer", "Moon starer"),
        ("python", "typhon"),
    ]:
        result = "anagrams" if is_anagram(first, second) else "not anagrams"
        print(f"{first!r} and {second!r}: {result}")


if __name__ == "__main__":
    # Self-tests
    assert is_anagram("listen", "silent") is True
    assert is_anagram("Astronomer", "Moon starer") is True
    assert is_anagram("python", "typhon") is True
    assert is_anagram("", "") is True
    assert is_anagram("a", "a") is True
    assert is_anagram("hello", "world") is False
    assert is_anagram("hello", "helloo") is False
    assert is_anagram("rat", "car") is False
    main()
