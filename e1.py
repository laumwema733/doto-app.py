import glob

my_files = glob.glob("files/*.txt")

for filepath in my_files:
    with open(filepath, 'r') as file_local:
        print(file_local.read())


print(my_files)