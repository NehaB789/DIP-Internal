#Creating an empty list

todo_list = []

#Creating the main menu
while True:
    print("\nTO-DO LIST")
    print("1. View items")
    print("2. Add items")
    print("3. Remove item")
    print("4. Quit")
    
#asking the user to pick an option from the menu
    choice = input("Enter your choice: ")

#if the user picks "1"
    if choice == "1":
        # if the list is empty print the list is empty
        if len(todo_list) == 0:
            print("The list is empty.")
        else:
            #otherwise print the items in the list
            print("\nItems:")
            for i in range(len(todo_list)):
                print(i + 1, "-", todo_list[i])
                
#if the user picks "2"
    elif choice == "2":
        while True:
            try:
                # ask how many items they would like to add
                num_items = int(input("How many items would you like to add? "))
                if 10 < num_items or 1 > num_items :
                    #ask user to re-enter how many items they would like to add if the value is not between 1-10
                    print("Please enter a number greater than 0 but less than 11.")
                    continue
                #ask user to re-enter how many items they would like to add if their input is invalid
                break
            except ValueError:
                print("Invalid input. Please enter a number.")
                
            # for the amount of items they would like to add, add each item to the list
        for i in range(num_items):
            item = input("Enter item " + str(i + 1) + ": ")
            todo_list.append(item)

        print("Items added.")

#if the user picks "3"
    elif choice == "3":
        # if the list is empty print the list is empty
        if len(todo_list) == 0:
            print("The list is empty.")
        else:
            #print the items in the list
            print("\nItems:")
            for i in range(len(todo_list)):
                print(i + 1, "-", todo_list[i])

            while True:
                #ask user to enter the numbfer of the item they'd like to remove
                try:
                    item_num = int(input("Enter the item number to remove: "))
                    # if the input is valid remove that item
                    if 1 <= item_num <= len(todo_list):
                        del todo_list[item_num - 1]
                        print("Item removed.")
                        break
                    #if the input is invalid print error message
                    else:
                        print("Invalid item number. Try again.")
                except ValueError:
                    print("Invalid input. Please enter a number.")
                    
#if the user picks "4"
    elif choice == "4":
        print("Goodbye!")
        break
#if the user's choice is invalid
    else:
        print("Invalid choice. Please enter either '1', '2', '3' or '4'.")
