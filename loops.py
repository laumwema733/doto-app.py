
user_prompt = "Enter a todo:"

todos= []

while True:
    todo = input(user_prompt)
    todos.append(todo)
    print(todos)
    if len(todos) == 3:
        break
print(f"Only {len(todos)} todos are available.")
