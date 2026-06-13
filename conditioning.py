# from functions import read_file, update_file

import functions
import time

now = time.strftime("%b %d, %y %H:%M:%S")

print(now)

while True:
        user_action = input("type add, show, edit , complete or exit: ")
        user_action = user_action.strip().lower()
        if user_action.startswith('add'):
            try:
                todo = user_action[4:]
                todos = functions.read_file()
                todos.append(todo +'\n')
                functions.update_file(todos)

            except ValueError:
                print("Invalid input")
                user_action = input("type add, show, edit , complete or exit: ")
                user_action = user_action.strip().lower()

        elif  user_action.startswith('show'):

            with open('todos.txt', 'r') as file:
                todos = file.readlines()

                for index ,task in enumerate(todos):
                    task = task.strip('\n')
                    print(f"{index + 1}. {task}")

        elif   user_action.startswith("edit"):
            try:
                todos = functions.read_file()
                number = int( user_action[5:]) - 1

                print('this is our current tasks: ', todos)
                new_todo = input(f"edit todo number {number + 1}: ")

                todos[number] = new_todo + '\n'
                # updating the file
                functions.update_file( todos)
                print('task edited ✅')

            except ValueError:
                print("Invalid input ⛔️ edit must follow with the number of the task you want to edit")
                user_action = input("type add, show, edit , complete or exit: ")
                user_action = user_action.strip().lower()
        elif  user_action.startswith("complete"):

            try:
                    task_complete_index =int(user_action[9:])
                    todos = functions.read_file()
                    for index, task in enumerate(todos):
                        print(f"{index + 1}. {task.strip('\n')}")

                    task_removed = todos[task_complete_index - 1]
                    todos.pop(task_complete_index - 1)
                    functions.update_file(todos)
                    print(f'task number {task_complete_index}.({task_removed.strip()}) was successfully completed 🎉')
            except (ValueError,IndexError):
                    if ValueError:
                        print("There is no such task in your todos file")
                        continue

        elif user_action.startswith("exit"):
            break
        else :
            print('hey, you entered an unrecognized command.')
print('Thank you for using our program 😉.')

# list comprehension
# new_todos=[item.strip() for item in todos]
# Map method using lamda
# new_todos = list(map(lambda toDo:toDo.strip(), todos))