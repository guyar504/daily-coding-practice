"""Day 1: prime check.

Determine whether an integer is prime by trial division up to sqrt(n).
"""

import math


def is_prime(n: int) -> bool:
    """Return True if n is prime, False otherwise."""
    if n < 2:
        return False
    if n in (2, 3):
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    # Check divisors of the form 6k +/- 1 up to sqrt(n).
    limit = int(math.isqrt(n))
    divisor = 5
    while divisor <= limit:
        if n % divisor == 0 or n % (divisor + 2) == 0:
            return False
        divisor += 6
    return True


def main() -> None:
    for n in [0, 1, 2, 3, 4, 17, 25, 29, 97, 100]:
        print(f"{n}: {'prime' if is_prime(n) else 'not prime'}")


if __name__ == "__main__":
    # Self-tests
    assert is_prime(2) is True
    assert is_prime(3) is True
    assert is_prime(5) is True
    assert is_prime(29) is True
    assert is_prime(97) is True
    assert is_prime(0) is False
    assert is_prime(1) is False
    assert is_prime(-7) is False
    assert is_prime(4) is False
    assert is_prime(9) is False
    assert is_prime(15) is False
    assert is_prime(25) is False
    assert is_prime(100) is False
    main()
