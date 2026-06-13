import functions
import FreeSimpleGUI as sg

label = sg.Text('Type in a to-do')
input_box = sg.InputText(tooltip="enter your todo",key= 'todo')
add_button = sg.Button('Add')

window =sg.Window('My To-Do-Up',layout=[[label],[input_box, add_button]],font=('Helvetica',20))

while True:
       event, values= window.read()
       print(event, values)

       match event:
           case 'Add':
               todos = functions.read_file()
               new_todos = values['todo']
               todos.append(new_todos + '\n')
               functions.update_file(todos)
           case sg.WINDOW_CLOSED:
               break
window.close()