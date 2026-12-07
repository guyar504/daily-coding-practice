"""Day 7: balanced parentheses.

Check whether the brackets in a string are correctly matched and
properly nested, using a stack. Supports (), [], and {}.
"""

PAIRS = {")": "(", "]": "[", "}": "{"}


def is_balanced(text: str) -> bool:
    """Return True if every bracket in text is matched and nested correctly."""
    stack: list[str] = []
    for char in text:
        if char in "([{":
            stack.append(char)
        elif char in ")]}":
            if not stack or stack.pop() != PAIRS[char]:
                return False
    return not stack


def main() -> None:
    for sample in ["()", "()[]{}", "(]", "([)]", "{[]}", "", "a + (b * [c - d])"]:
        print(f"{sample!r}: {'balanced' if is_balanced(sample) else 'not balanced'}")


if __name__ == "__main__":
    # Self-tests
    assert is_balanced("()") is True
    assert is_balanced("()[]{}") is True
    assert is_balanced("{[]}") is True
    assert is_balanced("") is True
    assert is_balanced("a + (b * [c - d])") is True
    assert is_balanced("(]") is False
    assert is_balanced("([)]") is False
    assert is_balanced("(((") is False
    assert is_balanced(")))") is False
    assert is_balanced("{[}]") is False
    main()
