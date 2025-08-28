quiz = [
    {
        "question": "Which language is used for web apps?",
        "options": ["1. Python", "2. Java", "3. HTML", "4. C++"],
        "answer": 3
    },
    {
        "question": "Which keyword is used to define a function in Python?",
        "options": ["1. func", "2. function", "3. def", "4. lambda"],
        "answer": 3
    },
    {
        "question": "Which tag is used to display images in HTML?",
        "options": ["1. <image>", "2. <img>", "3. <src>", "4. <pic>"],
        "answer": 2
    },
    {
        "question": "Which data structure uses FIFO (First In First Out)?",
        "options": ["1. Stack", "2. Queue", "3. Tree", "4. Graph"],
        "answer": 2
    },
    {
        "question": "Which of the following is a Python framework?",
        "options": ["1. Django", "2. Laravel", "3. Spring", "4. Angular"],
        "answer": 1
    }
]

score = 0

print("===== Welcome to the Quiz App =====\n")

# Loop through questions
for i, q in enumerate(quiz, start=1):
    print(f"Q{i}: {q['question']}")
    for opt in q["options"]:
        print(opt)
    
    # Take input and validate
    try:
        user_ans = int(input("Enter your choice (1-4): "))
    except ValueError:
        user_ans = 0

    if user_ans == q["answer"]:
        print("✅ Correct!\n")
        score += 1
    else:
        print(f"❌ Wrong! Correct Answer is {q['options'][q['answer']-1]}\n")

# Final Score
print("===== Quiz Completed =====")
print(f"Your Final Score: {score} / {len(quiz)}")
