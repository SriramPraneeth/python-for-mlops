

def flatten(numbers):
    result = []

    for d in numbers:

        if(isinstance(d, list)):
            result.extend(flatten(d))
        else:
            result.append(d)

    return result


numbers = [1, [2, [3, 4], 5], 6]

print(flatten(numbers))