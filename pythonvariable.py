marks = int(input("Enter your marks: "))

# Grade checking
if marks >= 90 and marks <= 100:
    grade = "A"
elif marks >= 80:
    grade = "B"
elif marks >= 70:
    grade = "C"
elif marks >= 60:
    grade = "D"
else:
    grade = "F"

# Feedback based on grade
if grade == "A":
    feedback = "Excellent work!"
elif grade == "B":
    feedback = "Good job!"
elif grade == "C":
    feedback = "Nice effort!"
elif grade == "D":
    feedback = "You passed!"
else:
    feedback = "You failed. Try again!"

# Output
print("Your grade is:", grade)
print("Feedback:", feedback)
