shopping_list = []

while True:
    print("\n--- Shopping List Manager ---")
    print("1. Add Item")
    print("2. Remove Item")
    print("3. View List")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        item = input("Enter item to add: ")
        shopping_list.append(item)
        print(item, "added!")
    
    elif choice == "2":
        item = input("Enter item to remove: ")
        if item in shopping_list:
            shopping_list.remove(item)
            print(item, "removed!")
        else:
            print("Item not found!")
    
    elif choice == "3":
        print("Current List:", shopping_list)
    
    elif choice == "4":
        print("Exiting... Goodbye! 👋")
        break
    
    else:
        print("Invalid option! Try again.")
