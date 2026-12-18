items = []

while True:
    print("----------------------")
    print("1. Add item")
    print("2. View items")
    print("3. Remove item")
    print("4. Quit")

    choice = int(input("Enter your choice: "))
    if choice == 1:
        item = input(" Please enter the item you want to add !!!")
        items.append(item)
        print(" Item Added")
    elif choice == 2:
        print(" Avaiable Items: ")
        for i, item in enumerate(items):
            print(f" {i+1}. {item}")
    elif choice == 3:
        item = input(" Please enter the item you want to add !!!")
        if item in items:
            items.remove(item)
            print(" Item has been removed")
        else:
            print("Item not found")
    elif choice == 4:
        break
    else:
        print(" Please print Valid Options")
