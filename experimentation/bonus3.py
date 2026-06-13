waiting_list = ['sen','ben','john']

sorted_list = sorted(waiting_list,reverse=False)
print(sorted_list)
print(waiting_list)

# waiting_list.sort()

for index, item in enumerate(waiting_list):
    print(f"{index + 1}. {item}")

