def display(data, *functions):
    for f in functions:
        data = f(data)
    return data


text = " Hello World "
res = display(text, str.strip, str.lower, lambda v: v.replace(" ", "_"))

print(res)
