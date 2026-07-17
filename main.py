tasks = []

while True:
    print("\n===== TO-DO LIST =====")
    print("1. Add task")
    print("2. View tasks")
    print("3. Delete task")
    print("4. Exit")

    option = input("Choose an option: ")

    if option == "1":
        task = input("Enter the task: ")
        tasks.append(task)
        print("Task added successfully!")

    elif option == "2":
        if len(tasks) == 0:
            print("No tasks yet.")
        else:
            print("\nYour tasks:")
            for i, task in enumerate(tasks, start=1):
                print(f"{i}. {task}")

    elif option == "3":
        if len(tasks) == 0:
            print("No tasks to delete.")
        else:
            for i, task in enumerate(tasks, start=1):
                print(f"{i}. {task}")

            delete = int(input("Task number to delete: "))
            tasks.pop(delete - 1)
            print("Task deleted!")

    elif option == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid option.")