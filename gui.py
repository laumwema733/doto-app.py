import functions
import FreeSimpleGUI as sg

label = sg.Text('Type in a to-do')
input_box = sg.InputText(tooltip="enter your todo",key= 'todo')
add_button = sg.Button('Add')
list_box = sg.Listbox(values= functions.read_file(), key='todos',
                      enable_events=True, size=(45,10))
edit = sg.Button('Edit')

window =sg.Window('My To-Do-Up',
                  layout=[[label],[input_box, add_button],[list_box, edit]]
                  ,font=('Helvetica',20))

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
           case "todos":
               window['todo'].update(value = values['todos'][0])
           case sg.WINDOW_CLOSED:
               break
window.close()