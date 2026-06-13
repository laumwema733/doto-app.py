import json

with open("questions.json", "r") as json_file:
    content = json_file.read()


data = json.loads(content)

score=0
for question in data:
    print(question["question_text"])
    for index,alternative in enumerate(question["alternatives"]):
        print(f"{index + 1}- {alternative}")
    user_answer = int(input('Enter your answer: '))
    question['user_answer'] = user_answer



for index, question in enumerate(data):
    if question['user_answer'] == question['correct_answer']:
        score+=1
        result= 'Correct Answer✅'
    else:
        result= ('Wronf Answer ❌')
    message = f"Q.{index + 1}.Your answer is: {question['user_answer']}({result}), "\
              f"correct answer: {question['correct_answer']}"
    print(message)


print(f"Score: {score} / {len(data)}")