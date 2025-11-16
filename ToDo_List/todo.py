print("Welcome to Mahima's To- Do List............")
to_do_list = []

def show_menu():
    print("\n===== TO-DO LIST MANAGER =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Remove Task")
    print("4. Exit")

while True:
    show_menu()
    choice = input("Enter choice (1-4): ")

    if choice == "1":
        task = input("Enter task: ")
        to_do_list.append(task)
        print("Task added!")

    elif choice == "2":
        if not to_do_list:
            print("No tasks available.")
        else:
            print("\nYour Tasks:")
            for i, t in enumerate(to_do_list, start=1):
                print(f"{i}. {t}")

    elif choice == "3":
        if not to_do_list:
            print("No tasks to remove.")
        else:
            for i, t in enumerate(to_do_list, start=1):
                print(f"{i}. {t}")
            index = int(input("Enter task number to remove: "))
            if 1 <= index <= len(to_do_list):
                removed = to_do_list.pop(index - 1)
                print(f"Removed: {removed}")
            else:
                print("Invalid number.")

    elif choice == "4":
        print("Exiting... Goodbye!")
        break

    else:
        print("Invalid choice! Try again.")
