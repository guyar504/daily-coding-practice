"""Day 3: palindrome check.

Determine whether a string reads the same forwards and backwards,
ignoring case and non-alphanumeric characters.
"""


def is_palindrome(text: str) -> bool:
    """Return True if text is a palindrome (case-insensitive, ignoring
    punctuation and spaces), False otherwise."""
    cleaned = "".join(ch.lower() for ch in text if ch.isalnum())
    left, right = 0, len(cleaned) - 1
    while left < right:
        if cleaned[left] != cleaned[right]:
            return False
        left += 1
        right -= 1
    return True


if __name__ == "__main__":
    for sample in ["racecar", "A man, a plan, a canal: Panama", "hello"]:
        print(f"{sample!r}: {is_palindrome(sample)}")


assert is_palindrome("racecar")
assert is_palindrome("RaceCar")
assert is_palindrome("A man, a plan, a canal: Panama")
assert is_palindrome("No 'x' in Nixon")
assert is_palindrome("")
assert is_palindrome("a")
assert not is_palindrome("hello")
assert not is_palindrome("python")
assert not is_palindrome("ab")
print("All palindrome checks passed.")
