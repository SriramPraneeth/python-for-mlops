import random

generated = random.randint(1, 100)

attempts = 1

while attempts <= 7:
    print(f" Attempt {attempts}")
    number = int(input("Please enter the Number"))
    attempts += 1
    if number == generated:
        print(" Guessed Correct Number!!")
        break
    elif number < generated:
        print("higher than predicted")
    else:
        print("lower than predicted")
