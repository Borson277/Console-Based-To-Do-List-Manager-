print("Welcome to your To-Do List Manager")

to_do_list = []

while True:
    print("\nOptions:")
    print("1. Add a task")
    print("2. View tasks")
    print("3. Remove a task")
    print("4. Exit")

    choice = input("Please select an option (1-4): ")

    if choice == '1':
        task = input("Enter the task you want to add: ")
        to_do_list.append(task)
        print(f"Task '{task}' added to your list.")

    elif choice == '2':
        if not to_do_list:
            print("Your to-do list is empty.")
        else:
            print("Your To-Do List:")
            for idx, task in enumerate(to_do_list, start=1):
                print(f"{idx}. {task}")

    elif choice == '3':
        if not to_do_list:
            print("Your to-do list is empty.")
        else:
            try:
                task_number = int(
                    input("Enter the number of the task you want to remove: "))
                if 1 <= task_number <= len(to_do_list):
                    removed_task = to_do_list.pop(task_number - 1)
                    print(f"Task '{removed_task}' removed from your list.")
                else:
                    print("Invalid task number.")
            except ValueError:
                print("Please enter a valid number.")

    elif choice == '4':
        print("Exiting the To-Do List Manager. Goodbye!")
        break

    else:
        print("Invalid option. Please select a number between 1 and 4.")
