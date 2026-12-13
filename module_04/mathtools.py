def is_prime(n):
    if n < 2:
        return False

    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False

    return True


def gcd(a, b):
    a, b = abs(a), abs(b)

    while b != 0:
        a, b = b, a % b

    return a


def lcm(a, b):
    if a == 0 or b == 0:
        return 0

    return abs(a * b) // gcd(a, b)


def factorial(n):
    if n < 0:
        raise ValueError("please provide positive number")

    result = 1

    for i in range(1, n + 1):
        result *= i

    return result


if __name__ == "__main__":
    print(is_prime(17))
    print(gcd(48, 18))
    print(lcm(4, 6))
    print(factorial(5))