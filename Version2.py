lists = {}

# Loading Data

def load_data():
    try:
        #Reading the file
        file = open("todo_list.txt", "r")

        for line in file:
            line = line.strip()

            if line == "":
                continue
            
# Retrieving the data
            if line.startswith("LIST:"):
                current_list = line[5:]
                lists[current_list] = []
            else:
                lists[current_list].append(line)
# Printing message
        file.close()
        print("Data loaded successfully.")

    except:
        print("No saved data found. Starting fresh.")


# Creating a list function
def create_list():
    #take the input, remove the spaces, make it all lowercase make it the name of the list
    name = input("\nEnter new list name: ").strip().lower()

#if the list already exists print list already exists, otherwise create list
    if name in lists:
        print("\nList already exists.")
    else:
        lists[name] = []
        print("\nList created.")


# Viewing a list function

#if no lists have been created display no lists available
def view_lists():
    if len(lists) == 0:
        print("No lists available.")

    #otherwise display the available lists
    else:
        print("\nLists:")
        for name in lists:
            print("-", name)


# Opening a list function
def open_list():
    #if no lists have been created display no lists available
    if len(lists) == 0:
        print("\nNo lists available.")
        return
    
#otherwise as the user to choose a list to open
    view_lists()
    name = input("\nEnter list name to open: ")

#display sub-menu
    if name in lists:
        while True:
            print(f"\n--- {name} ---")
            print("1. View items")
            print("2. Add item")
            print("3. Remove item")
            print("4. Back")

            c = input("\nEnter choice: ")

            if c == "1":
                # If the list is empty print - the list is empty
                if len(lists[name]) == 0:
                    print("\nThe list is empty.")
                else:
                    #otherwise display the items
                    for i in range(len(lists[name])):
                        print(i + 1, "-", lists[name][i])

            elif c == "2":
                #adding  items
                item = input("\nEnter item: ")
                lists[name].append(item)

                #removing items
            elif c == "3":
                #If the list is empty print - the list is empty
                if len(lists[name]) == 0:
                    print("\nThe list is empty.")
                else:
                    #otherwise display the items in the list
                    for i in range(len(lists[name])):
                        print(i + 1, "-", lists[name][i])

                        #ask the user to enter the item of the list they want to delete
                    item_num = input("\nEnter item number: ")

                    #If input is valid remove the item
                    if item_num.isdigit():
                        item_num = int(item_num)

                        if 1 <= item_num <= len(lists[name]):
                            del lists[name][item_num - 1]
                            print("\nItem removed.")
                            
                    #if input is invalid display invalid input and return to sub-menu
                        else:
                            print("\nInvalid number.")
                    else:
                        print("\nInvalid input.")
                        
                        # back

                        #go back to the main menu
            elif c == "4":
                break
            
            #if choice is invalid go back to the main menu
            else:
                print("\nInvalid choice.")

    else:
        print("\nList not found.")


# Deleting a list function
def delete_list():
    #if there are no lists display no lists available
    if len(lists) == 0:
        print("\nNo lists available.")
    else:
        #otherwise, ask user to enter the name of the list they want to delete
        view_lists()
        name = input("\nEnter list name to delete: ")

        #if the input is valid delete the list
        if name in lists:
            del lists[name]
            print("\nList deleted.")
            #if the input is invalid display list not found
        else:
            print("\nList not found.")


# Saving data
def save_data():
    #open a file called todo_list and begin writing
    file = open("todo_list.txt", "w")
    #for each list write LIST + the name of the lis then skip a line in the todo_list file
    for name in lists:
        file.write("LIST:" + name + "\n")
#under this, for each list write the items in the list followed by a space
        for item in lists[name]:
            file.write(item + "\n")

        file.write("\n")
#close the file
    file.close()



#retrieve the data from the todo_list file
load_data()

# main menu
while True:
    print("\nTO-DO LIST SYSTEM\n")
    print("1. Create new list")
    print("2. View lists")
    print("3. Open a list")
    print("4. Delete a list")
    print("5. Save and quit")

    choice = input("\nEnter your choice: ")

#if user's choise is 1, run the create new list function
    if choice == "1":
        create_list()
        
#if user's choice is 2, run the create view lists function
    elif choice == "2":
        view_lists()

#if user's choice is 3, run the open list function
    elif choice == "3":
        open_list()

#if user's choice is 4, run the delete list function
    elif choice == "4":
        delete_list()
        
#if user's choice is 5, run the save data function
    elif choice == "5":
        save_data()
        print("Data saved. Goodbye!")
        break
#otherwise print invalid choice
    else:
        print("Invalid choice.")
