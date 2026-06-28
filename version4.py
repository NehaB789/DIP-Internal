#import tkinter, fonts, fialdialog and os
from tkinter import *
from tkinter.font import Font
from tkinter import filedialog
import os

#create a tkinter window
root = Tk()
root.title("To-do List")
root.geometry("800x800")

#create a title
#assign fonts and style attributes to title
title_label = Label(
    root,
    text="To-Do List",
    font=("Arial", 32, "bold"),
)
title_label.pack(pady=10)


# Defining the font
my_font = Font(
    family="Arial",
    size=30,
    weight="bold"
)

# Creating a frame
my_frame = Frame(root)
my_frame.pack(pady=10)

# Creating a scrollbar
my_scrollbar = Scrollbar(my_frame)
my_scrollbar.pack(side=RIGHT, fill=Y)

# Creating a listbox
my_list = Listbox(
    my_frame,
    font=my_font,
    width=25,
    height=5,
    bg="white",
    bd=0,
    fg="black",
    highlightthickness=0,
    selectbackground="grey",
    activestyle="none"
)

my_list.pack(side=LEFT)

# Connecting scrollbar to listbox
my_list.config(yscrollcommand=my_scrollbar.set)
my_scrollbar.config(command=my_list.yview)

# Creating an entry frame
entry_frame = Frame(root)
entry_frame.pack(pady=20)

# Creating an "enter task" label
entry_label = Label(
    entry_frame,
    text="Enter Task:",
    font=("Arial", 18)
)
entry_label.pack(side=LEFT, padx=10)

# Creating an entry box
my_entry = Entry(
    entry_frame,
    font=("Arial", 24),
    bg="white",
    fg="black"
)
my_entry.pack(side=LEFT)

# Create button frame
button_frame = Frame(root)
button_frame.pack(pady=20)

# Functions

#deleting an item
def delete_item():
    my_list.delete(ANCHOR)

#adding an item
def add_item():
    task = my_entry.get().strip()  # removes leading/trailing spaces

    if task:  # only runs if task is not empty
        my_list.insert(END, task)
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
    #Removing selection bar
    my_list.selection_clear(0, END)

#deleting crossed off items
def delete_crossed():
    count = 0
    while count < my_list.size():
        if my_list.itemcget(count, "fg") == "light grey":
            my_list.delete(my_list.index(count))
        else:
            count += 1

#saving a list
def save_list():
    delete_crossed() # delete the crossed off items before saving the list
    #ask the user to create a file to save the data to, save it as txt if they do not
    file_name = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text Files", "*.txt")]
    )
#open the file and write each item in the list then skip a line, once done close the file
    if file_name:
        file = open(file_name, "w")

        for item in my_list.get(0, END):
            file.write(item + "\n")

        file.close()     
        
#opening a list
def open_list():
        #ask the user to choose a txt file to open
    file = filedialog.askopenfilename(
        filetypes=[("Text Files", "*.txt")]
    )
#read each line in the file strip it then add it to the list and close the file
    if file:
        my_list.delete(0, END)

        f = open(file, "r")

        for line in f:
            my_list.insert(END, line.strip())

        f.close()


#deleting a list
def delete_list():
    #ask the user to select a txt file
    file = filedialog.askopenfilename(
        filetypes=[("Text Files", "*.txt")]
    )
#delete the chosen file
    if file:
        os.remove(file)
        my_list.delete(0, END)

# Creating a Menu

my_menu = Menu(root)
root.config(menu=my_menu)

#Adding items to the menu
file_menu = Menu(my_menu, tearoff=False)
my_menu.add_cascade(label="File", menu=file_menu)

#Adding dropdown items
file_menu.add_command(label="Save List", command=save_list)
file_menu.add_command(label="Open List", command=open_list)
file_menu.add_separator()
file_menu.add_command(label="Delete List", command=delete_list)

# Creating Buttons
delete_button = Button(button_frame, text="Delete Item", command=delete_item)
add_button = Button(button_frame, text="Add Item", command=add_item)
cross_off_button = Button(button_frame, text="Cross Off Item", command=cross_off_item)
uncross_button = Button(button_frame, text="Uncross Item", command=uncross_item)
delete_crossed_button = Button(button_frame, text="Delete Crossed Items", command=delete_crossed)

# Buttons layout
delete_button.grid(row=0, column=0)
add_button.grid(row=0, column=1, padx=20)
cross_off_button.grid(row=0, column=2)
uncross_button.grid(row=0, column=3, padx=20)
delete_crossed_button.grid(row=0, column=4)


# Adding instructions to the user information box
user_information = Message(
    root,
    text = '''--------------------------------------- INSTRUCTIONS ---------------------------------------

once you have added the desired tasks to your list press "file" in the top bar of your screen and click "Save List", you must then save the file as "(whatever you want to name the list).txt"

if you want to save changes to an already existing list you will need to press "file" in the top bar of your screen then click "Save List" and select the list you would like to save the changes to then click "replace" 

If you want to open a list click "file" at the top of the screen then click "Open List" and select the file you would like to open

If you would like to delete a list file click "file" at the top of the screen then click "delete list" you must then select the file and click "open", the file will then delete

---------------------------------------PRIVACY WARNING---------------------------------------

Please do not enter any sensetive information on this site such as passwords for your own safety
''',
width = 600
    )
   
user_information.pack(pady=20)

root.mainloop()

