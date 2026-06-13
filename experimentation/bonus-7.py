from unicodedata import digit

password = input("Enter new password: ")

result ={}
if len(password) <= 8:
    result['is_length_greater_more_8'] = True
else:
    result['length']= False
is_digit = False

for i in password:
    if i.isdigit():
        is_digit = True
result['is_digit_included']= is_digit

is_uppercase = False
for i in password:
    if i.isupper():
        is_uppercase = True
result['is_uppercase_included']= is_uppercase

print(result)
# print(all(result))

if all(result):
    print('strong password')
else:
    print('weak password')