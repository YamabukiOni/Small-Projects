tasks = []
while True:
    print("==== TO DO LIST ====")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Remove Task")
    print("4. Quit")

    choice = input("Choose an option: ")
    print(choice)

    if choice == "2":
        task = input("Enter task: ")
        tasks.append(task)
        print("Task added!")

    if choice == "1":
        print("\ntasks:")
        for task in tasks:
            print(f"- {task}")
        for i, task in enumerate(tasks, start=1):
            print(f'{i}. {task}')

    if choice == "4":
        print("Goodbye!")
        break

    if choice == "3":
        for i, task in enumerate(tasks, start=1):
            print(f'{i}. {task}')

        number = int(input("Task number to remove:"))
        tasks.pop(number - 1)
        print("Task removed!")