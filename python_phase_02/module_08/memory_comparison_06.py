import sys

squares_list = [i ** 2 for i in range(1000000)]
squares_generator = (i ** 2 for i in range(1000000))
list_size = sys.getsizeof(squares_list)
generator_size = sys.getsizeof(squares_generator)

print(f"List memory usage: {list_size} bytes")
print(f"Generator memory usage: {generator_size} bytes")
print(f"Difference: {list_size - generator_size} bytes")

print(f"List memory usage: {list_size / (1024 ** 2):.2f} MB")

