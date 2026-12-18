n = int(input("Please enter the range of numbers"))


def primes_sieve(n):
    values = [True] * (n + 1)

    values[0] = False
    values[1] = False
    for p in range(2, n + 1):

        if values[p]:
            for num in range(p * p, n + 1, p):
                values[num] = False
    prime_numbers = [i for i, num in enumerate(values) if num]
    return prime_numbers


print(f" Prime numbers Until {n} are {primes_sieve(n)}")
