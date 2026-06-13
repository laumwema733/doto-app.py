def get_average():
    with open('../files/data.txt', 'r') as f:
        data = f.readlines()
    values = [float(data.strip('\n')) for data in data[1:]]

    average_local = sum(values) / float(len(values))

    return average_local




average = get_average()

print(average)