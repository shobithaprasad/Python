questions = [
    {
        "question":"What is the capital of France?",
        "options":["A. Berlin", "B. Paris", "C. Madrid", "D. Rome"],
        "answer":"B"
    },
    {
        "question":"Which planet is known as the Red Planet?",
        "options":["A. Earth", "B. Venus", "C. Mars", "D. Jupiter"],
        "answer":"C"
    },
    {
        "question":"What is the capital of India?",
        "options":["A. Karnataka", "B. New Delhi", "C. Kerala", "D. Gujarat"],
        "answer":"B"
    }
]

#logic

score = 0
for q in questions:
    print("\n" + q["question"])
    for option in q["options"]:
        print(option)
    user_ans = input("Enter Your Option : ").upper()

    if user_ans == q["answer"]:
        print("Correct Answer!")
        score += 1
    else:
        print(f"Wrong!!! the correct answer is {q['answer']}")

print(f"\nYour final score is : {score} out of {len(questions)}")