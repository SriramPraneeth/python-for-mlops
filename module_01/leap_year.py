"""7. Write a script that checks whether a year (stored as a variable) is a leap year. Print the result
with an explanation."""

year = int(input("please enter the year"))

if year % 400 == 0:
    print(" Leap Year")
elif year % 100 == 0:
    print(" Not a Leap year")
elif year % 4 == 0:
    print(" Leap Year")
else:
    print(" Not a Leap year")
