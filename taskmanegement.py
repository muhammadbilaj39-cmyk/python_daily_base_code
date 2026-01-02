#
# all_task = [
#     ['To Eat', 'Low', 'Not Done'],
#     ['To Work', 'High', 'Not Done'],
#     ['To Sleep', 'Medium', 'Not Done']
# ]
#
# while True:
#     print('Task Management Menu')
#     print("1. Add task")
#     print("2. Display task")
#     print("3. Mark a task as completed")
#     print("4. Delete a task")
#     print("5. Quit")
#
#     choice = int(input('What do you want to do (1/2/3/4/5): '))
#
#     if choice == 1:
#         title = input('Enter task\'s Title: ')
#         priority = input('Enter task\'s Priority: ')
#         status = 'not done'
#         new_task = [title, priority, status]
#         all_task.append(new_task)
#         print('Your task added Successfully!')
#     elif choice == 2:
#         for i in range(len(all_task)):
#             print('--------------------------------')
#             print('Task No: ', i)
#             print('Title: ', all_task[i][0])
#             print('Priority: ', all_task[i][1])
#             print('Status: ', all_task[i][2])
#             print('--------------------------------')
#     elif choice == 3:
#         task_no = int(input('Enter Task No to Mark it as Completed: '))
#
#         for i in range(len(all_task)):
#             if task_no == i:
#                 all_task[task_no][2] = 'Completed'
#                 print('--------------------------------')
#                 print('Task Marked as Completed')
#                 print('--------------------------------')
#                 break
#         else:
#             print('--------------------------------')
#             print('Task not Found!')
#             print('--------------------------------')
#     elif choice == 4:
#         task_no = int(input('Enter Task No to Mark it as Completed: '))
#
#         del all_task[task_no]
#
#         print('Task Deleted Successfully!')
#     elif choice == 5:
#         print('--------------------------------')
#         print('Thanks for using Task Management System')
#         print('--------------------------------')
#         break


tasks = []

while True:
    print("\nTask Manager Menu")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Mark Task as Done")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        task = input("Enter a task: ")
        tasks.append(task)
        print("Task added!")

    elif choice == "2":
        if len(tasks) == 0:
            print("No tasks yet!")
        else:
            print("Tasks:")
            for i, t in enumerate(tasks, start=1):
                print(i, t)

    elif choice == "3":
        if len(tasks) == 0:
            print("No tasks to mark as done!")
        else:
            for i, t in enumerate(tasks, start=1):
                print(i, t)
            task_num = int(input("Enter task number to mark as done: "))
            if 1 <= task_num <= len(tasks):
                tasks[task_num - 1] += " (Done)"
                print("Task marked as done!")
            else:
                print("Invalid number!")

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid choice! Enter 1-4.")
