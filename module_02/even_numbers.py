numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]

even_numbers = [num for num in numbers if num % 2 == 0]

even_numbers.sort(reverse=True)

print(f" even Numbers are {even_numbers}")
