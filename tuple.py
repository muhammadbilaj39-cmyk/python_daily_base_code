# Create an empty list to hold our task tuples
tasks = []

while True:
    print("\n--- Tuple Task Manager ---")
    print("1. Add Task (Tuple)")
    print("2. View Tasks")
    print("3. Mark as Done")
    print("4. Delete Task")
    print("5. Exit")

    choice = input("Select an option: ")

    if choice == '1':
        name = input("Task Name: ")
        priority = input("Priority (High/Med/Low): ")
        # We create a TUPLE: (Name, Priority, Status)
        new_task = (name, priority, "Not Done")
        tasks.append(new_task)
        print("Task added as a tuple!")

    elif choice == '2':
        print("\nYour Tasks:")
        for i, task in enumerate(tasks, start=1):
            # To access tuple items, we use index numbers: [0], [1], [2]
            print(f"{i}. {task[0]} | Priority: {task[1]} | Status: {task[2]}")

    elif choice == '3':
        num = int(input("Task number to complete: ")) - 1
        # Because Tuples are 'locked', we can't just change task[2] = "Done".
        # We must create a NEW tuple and put it in that spot.
        old_task = tasks[num]
        updated_task = (old_task[0], old_task[1], "Done")
        tasks[num] = updated_task
        print("Task marked as Done!")

    elif choice == '4':
        num = int(input("Task number to delete: ")) - 1
        removed = tasks.pop(num)
        print(f"Removed: {removed[0]}")

    elif choice == '5':
        break

