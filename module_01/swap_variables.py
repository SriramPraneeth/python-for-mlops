"""
1.Write a script that takes two variables, swaps their values without a temp variable, and prints
before/after.
"""

a = 10
b = 20
print(f" Values before Swap are: a is  {a} and b is {b} ")

a, b = b, a

print(f" Values after Swap are: a is  {a} and b is {b} ")
