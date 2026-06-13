# from main import todos

while True:
    user_action = input("type add, show, edit , complete or exit: ")
    match user_action.strip().lower():
        case 'add':
            todo = input("Enter a to do: ") + "\n"
            # file = open('todos.txt', 'r')
            with open('../todos.txt', 'r') as file:
                todos = file.readlines()
                todos.append(todo)
            # file.close()

            with open('../todos.txt', 'w') as file:
                file.writelines(todos)
        case 'show':
            with open('../todos.txt', 'r') as file:
                todos = file.readlines()
                # list comprehension
                # new_todos=[item.strip() for item in todos]
                # Map method using lamda
                new_todos = list(map(lambda toDo:toDo.strip(), todos))

                for index ,task in enumerate(todos):
                    task = task.strip()
                    print(f"{index + 1}. {task}")
        case "edit":
            number = int( input("Number of todo to edit: "))
            number -= 1

            with open('../todos.txt', 'r') as file:
                todos = file.readlines()
                print('this is our current to do', todos)

            new_todo = input(f"edit todo number {number}: ")

            todos[number] = new_todo + '\n'
            # updating the file
            with open('../todos.txt', 'w') as file:
               file.writelines(todos)
               print('file updated ')
        case "complete":
            for index, task in enumerate(todos):
                print(f"{index + 1}. {task.strip('\n')}")

            task_complete_index =int(input("Number of todo to complete: "))
            with open("../todos.txt", "r") as file:
                todos = file.readlines()

            task_removed = todos[task_complete_index - 1]
            todos.pop(task_complete_index - 1)
            with open('../todos.txt', 'w') as file:
                file.writelines(todos)
            print(f'task number {task_complete_index}.{task_removed}  was successfully completed 🎉')
        case 'exit':
            break
        case _:
            print('hey, you entered an unrecognized command.')
print('Bye')

