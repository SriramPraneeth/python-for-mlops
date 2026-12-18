"""2.Write a temperature converter: Celsius → Fahrenheit and back. Use f-strings to print results to
2 decimal places"""

temperature = float(input("please enter Temperature in Celsius: "))

temp_in_fh = (temperature * (9 / 5)) + 32

temp_in_cel = (temp_in_fh - 32) * (5 / 9)
print(f" temperature in Fahrenheit {temp_in_fh:.2f}")
print(f" temperature in Celsius {temp_in_cel:.2f}")
