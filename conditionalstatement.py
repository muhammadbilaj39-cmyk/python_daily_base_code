# marks = int(input("Enter your marks: "))
#
# # Grade checking
# if marks >= 90 and marks <= 100:
#     grade = "A"
# elif marks >= 80:
#     grade = "B"
# elif marks >= 70:
#     grade = "C"
# elif marks >= 60:
#     grade = "D"
# else:
#     grade = "F"
#
# # Feedback based on grade
# if grade == "A":
#     feedback = "Excellent work!"
# elif grade == "B":
#     feedback = "Good job!"
# elif grade == "C":
#     feedback = "Nice effort!"
# elif grade == "D":
#     feedback = "You passed!"
# else:
#     feedback = "You failed. Try again!"
#
# # Output
# print("Your grade is:", grade)
# print("Feedback:", feedback)


# Simple Python Quiz

# 1. Display a welcome message
print("Welcome to the Python Quiz!")
print("Answer the following questions and test your knowledge.\n")

# 2. Create a list of questions with choices and correct answer
questions = [
    {
        "question": "What is the capital of France?",
        "choices": ["A. Paris", "B. London", "C. Rome", "D. Berlin"],
        "answer": "A"
    },
    {
        "question": "Which language is used for web apps?",
        "choices": ["A. Python", "B. JavaScript", "C. C++", "D. Java"],
        "answer": "B"
    },
    {
        "question": "What does CPU stand for?",
        "choices": ["A. Central Process Unit", "B. Central Processing Unit", "C. Computer Personal Unit",
                    "D. Central Peripheral Unit"],
        "answer": "B"
    }
]

# 7. Initialize user score
score = 0

# 3. Loop through questions
for q in questions:
    print(q["question"])
    for choice in q["choices"]:
        print(choice)

    # 4. Take user input
    user_answer = input("Enter your answer (A/B/C/D): ").upper()

    # 5 & 6. Check answer and provide feedback
    if user_answer == q["answer"]:
        print("Correct!\n")
        score += 1
    else:
        print(f"Incorrect! The correct answer was {q['answer']}.\n")

# 7. Display total score
print(f"Quiz Completed! Your total score is {score} out of {len(questions)}.")


