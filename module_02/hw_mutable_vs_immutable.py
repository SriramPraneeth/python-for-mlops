# Mutable Type - List


list1 = [10, 20, 30]
list2 = list1

list2.append(40)

print("List 1:", list1)
print("List 2:", list2)

# Immutable Type - Tuple
tuple1 = (10, 20, 30)
tuple2 = tuple1

tuple2 = tuple2 + (40,)

print("Tuple 1:", tuple1)
print("Tuple 2:", tuple2)


# Immutable Type - String

string1 = "Hello"
string2 = string1

string2 += " World"

print("String 1:", string1)
print("String 2:", string2)
