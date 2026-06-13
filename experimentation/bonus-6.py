from datetime import datetime
# current_date = datetime.today().strftime('%Y-%m-%d')
# print(current_date)
# print(current_date.strftime("%B %d, %Y"))

current_date  = datetime.now().strftime("%m-%d-%Y %h:%M:%S")
print(current_date)
mood = input('How do you rate your mood today from 1 to 10? ')
journal = input("Let your thoughts flow:\n ")

with open(f"../journal/{current_date}.txt", 'w') as file:
    file.write(f"{mood}\n\n")
    file.write(journal)
