#import tkinter and fonts

from tkinter import *
from tkinter.font import Font

#create a tkinter window
root = Tk()
root.title("To-do List")
root.geometry("700x700")

# Defining font
my_font = Font(
    family="arial",
    size=30,
    weight="bold"
)

# Creating frame
my_frame = Frame(root)
my_frame.pack(pady=10)

# Creating scrollbar
my_scrollbar = Scrollbar(my_frame)
#pack scrollbar to the left right of the frame
my_scrollbar.pack(side=RIGHT, fill=Y)

# Creating listbox
my_list = Listbox(
    my_frame,
    #assigning styles and colours
    bg="white",
    fg="black",
    selectbackground="light grey",
    font=my_font,
    width=25,
    height=5,
    bd=0,
    highlightthickness=0,
    activestyle="none"
)

#pack listbox to the left side of the frame
my_list.pack(side=LEFT)

# Connecting scrollbar to listbox
my_list.config(yscrollcommand=my_scrollbar.set)
my_scrollbar.config(command=my_list.yview)

# Creating an entry box
my_entry = Entry(root, font=("Arial", 24))
my_entry.pack(pady=20)

# Creating button frame
button_frame = Frame(root)
button_frame.pack(pady=20)

# Functions

#deleting an item
def delete_item():
    my_list.delete(ANCHOR)
    
# adding an item
def add_item():
    item = my_entry.get().strip()  # Removes spaces from the beginning and end

    if item:  # Only add if the entry isn't blank
        my_list.insert(END, item)
        my_entry.delete(0, END)

#Crossing off an item
def cross_off_item():
    my_list.itemconfig(
        my_list.curselection(),
        fg="light grey"
    #Removing selection bar
    )
    my_list.selection_clear(0, END)

#Uncrossing off an item
def uncross_item():
    my_list.itemconfig(
        my_list.curselection(),
        fg="black"
    )
    #Re-adding selection bar
    my_list.selection_clear(0, END)

#deleting crossed items   
def delete_crossed():
    #loop through every item of the list and delete every one that has a light grey font
    count = 0
    while count < my_list.size():
        if my_list.itemcget(count, "fg") == "light grey":
            my_list.delete(my_list.index(count))
        else:
            count += 1

# Creating Menu
my_menu = Menu(root)
root.config(menu=my_menu)

#Adding items to the menu
file_menu = Menu(my_menu, tearoff=False)
my_menu.add_cascade(label="File", menu=file_menu)


# Creating Buttons
delete_button = Button(button_frame, text="Delete Item", command=delete_item)
add_button = Button(button_frame, text="Add Item", command=add_item)
cross_off_button = Button(button_frame, text="Cross Off Item", command=cross_off_item)
uncross_button = Button(button_frame, text="Uncross Item", command=uncross_item)
delete_crossed_button = Button(button_frame, text="Delete Crossed", command=delete_crossed)

# Buttons layout
delete_button.grid(row=0, column=0)
add_button.grid(row=0, column=1, padx=20)
cross_off_button.grid(row=0, column=2)
uncross_button.grid(row=0, column=3, padx=20)
delete_crossed_button.grid(row=0, column=4)

# Adding instructions to the user information box
user_information = Label(
    root,
    text="PRIVACY WARNING\n\nPlease do not enter any sensitive information on this site such as passwords for your own safety",
)

user_information.pack(pady=20)    
root.mainloop()
