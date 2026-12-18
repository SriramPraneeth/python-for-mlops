fruits = ["apple", "banana", "grapes", "orange"]
colors = ["red", "yellow", "purple", "orange"]


def enumerate_zipped(fruits, colors):
    zipped_list = list(enumerate(zip(fruits, colors)))

    for index, (name, color) in zipped_list:
        print(f"Index {index}: {name} -> {color} ")


enumerate_zipped(fruits, colors)
