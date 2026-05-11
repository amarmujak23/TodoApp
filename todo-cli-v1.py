"""
List available options and user input > Based on user input
Type "add" to add a todo, type "show" to show the list, type "edit" to edit a todo, type "complete" to take off a todo from the list 
and finally "exit" to leave the program
User input, show list of all items, be able to edit based on the number from the list, delete item from list and exit program.
User input needs to be saved from earlier
"""

import time 
import os


def clear():
    #'nt' is the name for Windows, 'posix' is for Mac and Linux
    os.system('cls' if os.name == 'nt' else 'clear')

todo_list = [ ]

#Add command logic

def add_todo():
    clear()
    add_todo = input("Type your todo: ").lower()
    todo_list.append(add_todo)  # Adds the todo to the list (Append)
    time.sleep(0.5)
    print("Todo added.")

#Intro

print("Welcome user")
time.sleep(1)

while True:
    user_input = input("Type add, show, edit, complete or exit: ").lower()
    
    if user_input.strip().startswith("add"):
        add_todo()
  
    
    #Command show

    elif user_input.strip() == "show":
        clear()
        if len(todo_list) == 0: # If the list is empty, it will print "No todos in the list"
            time.sleep(1)
            clear()
            print("There's nothing in your todo list.")
            time.sleep(1)
        else:
            for i, v in enumerate(todo_list):  # i = index number, v = value of the list
                print(f"#{i}", v)


       #Command edit         

    elif user_input.strip().startswith("edit"):
            clear()
            for i, v in enumerate(todo_list):
                print(f"#{i}", v)
            try:
                edit_todo = int(input("Type the number of the todo you want to edit: "))

                if edit_todo >= len(todo_list) or edit_todo < 0: # If edit_todo is greater than or equal to the length of the list or less than 0, it is an invalid index
                    clear()
                    print("Invalid index")
                else:
                    if edit_todo < len(todo_list) and edit_todo >= 0: # Checks if the index number is valid (within the range of the list) before allowing the user to edit the todo
                        clear()
                        new_todo = input("Type the new todo: ")
                    todo_list[edit_todo] = new_todo  # edit the todo based on the index number of the list and replace it with the new todo
            except ValueError:                       # Catches the error if the user inputs a non-integer value for the index number
                time.sleep(0.5)
                clear()                       
                print("Invalid input. Please enter a valid number.")


       #Command complete
    elif user_input.strip().startswith("complete"):
            clear()
            for i, v in enumerate(todo_list):
                print(f"#{i}", v)
            try:
                complete_todo = int(input("Type the number of the todo you want to complete: "))
                
                if complete_todo >= len(todo_list) or complete_todo < 0: # If complete_todo is greater than or equal to the length of the list or less than 0, it is an invalid index
                    clear()
                    print("Invalid index")
                else:
                    if complete_todo < len(todo_list) and complete_todo >= 0: # Checks if the index number is valid (within the range of the list) before allowing the user to complete the todo
                        clear()
                        todo_list.pop(complete_todo)    # ".pop()" Removes the todo based on the index number of the list
                        time.sleep(0.5)
                        print("Todo completed.") 
            except ValueError:                       # Catches the error if the user inputs a non-integer value for the index number
                print("Invalid input. Please enter a valid number.") 




    #Command exit and invalid command

    elif user_input.strip() == "exit":
        clear()
        print("Goodbye!")
        break

    if user_input.strip() not in ["add", "show", "edit", "complete", "exit"]:
        clear()
        print("Invalid command. Please try again.")


"""
Python enumerate example:

a = ["Python", "Java", "C++"]
for i, v in enumerate(a):
    print(i, v)

"""

"""
Extract command logic into functions

Right now the main loop contains a lot of repeated logic and nested branches. Move add, show, edit, and complete into separate functions like add_todo(), show_todos(), edit_todo(), and complete_todo().
This makes the loop cleaner and improves readability by separating behavior from flow control.
Remove the unnecessary loop in add

The for i, v in enumerate(todo_list): ... break is effectively doing nothing useful. After todo_list.append(add_todo), just print the confirmation once.
That avoids confusing control flow and makes the intent clear.
Simplify index validation and avoid duplicate checks

Both edit and complete repeat if edit_todo >= len(todo_list) or edit_todo < 0 and then nest the same condition again.
Use a single validation helper or one clear if/else path, and only update/remove the list after validation succeeds. This reduces logic duplication and makes error handling more robust.
"""