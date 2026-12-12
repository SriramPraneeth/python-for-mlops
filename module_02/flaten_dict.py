data = {
    "a": [1, 2],
    "b": [3, 4],
    "c": [5, 6, 7],
    "d": [8, 9, 10]
}

def flaten_list(data):

    values = data.values()

    return[num for val in values for num in val]


print(f" flattened Dictionary values are {flaten_list(data)}")