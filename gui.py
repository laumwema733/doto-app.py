import functions
import FreeSimpleGUI as sg

label = sg.Text('Type in a to-do')
input_box = sg.InputText(tooltip="enter your todo",key= 'todo')
add_button = sg.Button('Add')
list_box = sg.Listbox(values= functions.read_file(), key='todos',
                      enable_events=True, size=(45,10))
edit_button = sg.Button('Edit')
complete_button = sg.Button('Complete')
exit_button = sg.Button('Exit')

layout=[[label],[input_box, add_button],[list_box, edit_button, complete_button],
        [exit_button]]
window =sg.Window('My To-Do-Up',
                  layout,font=('Helvetica',20))

while True:
       event, values= window.read()
       print(event)
       print(values)
       print(values['todos'])

       match event:
           case 'Add':
               todos = functions.read_file()
               new_todos = values['todo']
               todos.append(new_todos + '\n')
               functions.update_file(todos)
               window['todos'].update(values=todos)

           case 'Edit':
               todo_to_edit = values['todos'][0]
               new_todos = values['todo']

               todos = functions.read_file()
               index = todos.index(todo_to_edit)
               todos[index] = new_todos + '\n'
               functions.update_file(todos)
               window['todos'].update(values = todos)
           case 'Complete':
               todo_complete = values['todos'][0]
               todos = functions.read_file()
               todos.remove(todo_complete)
               functions.update_file(todos)
               window['todos'].update(values = todos)
               window['todo'].update(value = '')
           case 'Exit':
               break
           case "todos":
               window['todo'].update(value = values['todos'][0])
           case sg.WINDOW_CLOSED:
               break
window.close()