# Simple Calculator

# Take input from the user
# num1 = float(input("Enter first number: "))
# num2 = float(input("Enter second number: "))
#
# print("Choose an operator:")
# print("+  for Addition")
# print("-  for Subtraction")
# print("*  for Multiplication")
# print("/  for Division")
#
# operator = input("Enter operator: ")

# Perform calculation
# if operator == "+":
#     print("Result:", num1 + num2)
#
# elif operator == "-":
#     print("Result:", num1 - num2)
#
# elif operator == "*":
#     print("Result:", num1 * num2)
#
# elif operator == "/":
#     if num2 != 0:
#         print("Result:", num1 / num2)
#     else:
#         print("Error: Division by zero")
#
# else:
#     print("Invalid operator")

# print("Welcome to Simple Calculator")
#
# while True:
#     print("\nMenu:")
#     print("1. Add")
#     print("2. Subtract")
#     print("3. Multiply")
#     print("4. Divide")
#     print("5. Exit")
#
#     choice = input("Enter your choice (1-5): ")
#
#     if choice == "5":
#         print("Exiting Calculator. Goodbye!")
#         break
#
#     if choice in ["1", "2", "3", "4"]:
#         num1 = float(input("Enter first number: "))
#         num2 = float(input("Enter second number: "))
#
#         if choice == "1":
#             print("Result:", num1 + num2)
#         elif choice == "2":
#             print("Result:", num1 - num2)
#         elif choice == "3":
#             print("Result:", num1 * num2)
#         elif choice == "4":
#             if num2 != 0:
#                 print("Result:", num1 / num2)
#             else:
#                 print("Cannot divide by zero!")
#     else:
#         print("Invalid choice. Try again.")


numbers = [
    12, 45, 7, 89, 23, 56, 3, 91, 34, 68,
    15, 27, 49, 60, 72, 5, 18, 80, 42, 31
]
print(numbers)

numbers = [
    12, 45, 7, 89, 23, 56, 3, 91, 34, 68,
    15, 27, 49, 60, 72, 5, 18, 80, 42, 31
]

print(sum(numbers))

numbers = [
    12, 45, 7, 89, 23, 56, 3, 91, 34, 68,
    15, 27, 49, 60, 72, 5, 18, 80, 42, 31
]

print(min(numbers))

numbers = [
    12, 45, 7, 89, 23, 56, 3, 91, 34, 68,
    15, 27, 49, 60, 72, 5, 18, 80, 42, 31
]

even_count = 0
for num in numbers:
    if num % 2 == 0:
        even_count += 1
print("Even numbers count:", even_count)

numbers = [
    12, 45, 7, 89, 23, 56, 3, 91, 34, 68,
    15, 27, 49, 60, 72, 5, 18, 80, 42, 31
]

count_50 = 0
for num in numbers:
    if num > 50:
        count_50 += 1
print("Numbers greater than 50:", count_50)

numbers = [
    12, 45, 7, 89, 23, 56, 3, 91, 34, 68,
    15, 27, 49, 60, 72, 5, 18, 80, 42, 31
]

odd_count =0
for num in numbers:
    if num %2 !=0:
     odd_count += 1
print("odd numbers count:",odd_count)

