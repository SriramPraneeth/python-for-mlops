"""
5. Write a script that takes a price and tax rate, computes the total, and prints a formatted receipt
line.

"""

price = float(input("Please enter the Price"))
tax_percentage = float(input("Please enter tax percentage"))

tax_amount = price * (tax_percentage / 100)

total = price + tax_amount

print(
    f" Price is : ${price} , tax Percantage is {tax_percentage} , tax amount is ${tax_amount} and total is ${total}"
)
