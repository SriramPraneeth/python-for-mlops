def is_prime(n: int) -> bool:
    """Check whether a number is prime.

    Args:
        n (int): Number to check.

    Returns:
        bool: True if the number is prime, otherwise False.

    Raises:
        TypeError: If n cannot be compared with an integer.

    Example:
        >>> is_prime(17)
        True
    """
    if n < 2:
        return False

    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False

    return True


def gcd(a: int, b: int) -> int:
    """Calculate the greatest common divisor of two integers.

    Args:
        a (int): First number.
        b (int): Second number.

    Returns:
        int: Greatest common divisor of the two numbers.

    Raises:
        TypeError: If either input does not support abs().

    Example:
        >>> gcd(48, 18)
        6
    """
    a, b = abs(a), abs(b)

    while b != 0:
        a, b = b, a % b

    return a


def lcm(a: int, b: int) -> int:
    """Calculate the least common multiple of two integers.

    Args:
        a (int): First number.
        b (int): Second number.

    Returns:
        int: Least common multiple, or zero if either input is zero.

    Raises:
        TypeError: If the inputs do not support the required arithmetic.

    Example:
        >>> lcm(4, 6)
        12
    """
    if a == 0 or b == 0:
        return 0

    return abs(a * b) // gcd(a, b)


def factorial(n: int) -> int:
    """Calculate the factorial of a non-negative integer.

    Args:
        n (int): Number for which the factorial is calculated.

    Returns:
        int: Factorial of the given number.

    Raises:
        ValueError: If the number is negative.

    Example:
        >>> factorial(5)
        120
    """
    if n < 0:
        raise ValueError("please provide positive number")

    result = 1

    for i in range(1, n + 1):
        result *= i

    return result


print(is_prime(17))
print(gcd(48, 18))
print(lcm(4, 6))
print(factorial(5))
