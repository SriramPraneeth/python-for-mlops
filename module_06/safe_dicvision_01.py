def safe_division(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return " Divisor number can't be Zero please enter a Non Zero number"
    except TypeError:
        return " Invalid data type has been provided please provide numeric values "


print(safe_division(10, 2))
print(safe_division(10, 0))
print(safe_division(10, "abc"))
