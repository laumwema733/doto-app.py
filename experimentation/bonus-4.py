
contents =['All carrots are to be slice longitudinally', 'the carrots were reportedly sliced','The slice process was well presented']
filenames = ['doc.txt', 'report.txt', 'presentation.txt']


for filename,content in zip(filenames, contents):

    with open(f"../files/{filename}", "w") as file:
        file.write(content)