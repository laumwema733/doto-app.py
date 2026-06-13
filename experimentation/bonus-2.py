# user_prompt = input("Enter email: ")
#
# while user_prompt.find("@") :
#     user_prompt = input("Enter email: ")
#     print("Please enter a email.")
#     user_prompt = input("Enter email: ")




# while True:
#     command = input("> ")
#     print('Echo', command)
#     if command.lower() == 'exit':
#         break
#

list =[]

while True:
    user_input = input("Enter your word ")
    if user_input != 'exit':
      list.append(user_input.capitalize())
    else:
        break
print(list)


