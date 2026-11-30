# ==================================
#        TO-DO LIST MANAGER
# ==================================

# Store all tasks in an empty list
tasks = []


# Function to add a new task
def add_task():

    task_name = input("Enter task name: ")

    if task_name.strip() == "":
        print("Task name cannot be empty!")

    else:
        task = (task_name, "Pending")
        tasks.append(task)

        print("Task added successfully!")


# Function to display all tasks
def view_tasks():

    if len(tasks) == 0:
        print("No tasks available.")

    else:
        print("\n========== YOUR TASKS ==========")

        for index, task in enumerate(tasks):
            print(f"{index + 1}. {task[0]} - {task[1]}")

        print("================================")

# Function to search for a task
def search_task():

    search_name = input("Enter task name to search: ")

    found = False

    for task in tasks:

        if search_name.lower() in task[0].lower():
            print("Task Found:", task[0])
            print("Status:", task[1])
            found = True

    if not found:
        print("Task not found.")

# Function to remove a task
def remove_task():

    view_tasks()

    if len(tasks) == 0:
        return

    try:
        choice = int(input("Enter task number to remove: "))

        if 1 <= choice <= len(tasks):

            removed_task = tasks.pop(choice - 1)

            print(removed_task[0], "removed successfully!")

        else:
            print("Invalid task number.")

    except ValueError:
        print("Please enter a valid number.")

# Function to mark a task as completed
def mark_done():

    view_tasks()

    if len(tasks) == 0:
        return

    try:
        choice = int(input("Enter task number to mark as done: "))

        if 1 <= choice <= len(tasks):

            # Get the selected task
            task_name = tasks[choice - 1][0]

            # Replace the old tuple with a new tuple
            tasks[choice - 1] = (task_name, "Done")

            print("Task marked as completed!")

        else:
            print("Invalid task number.")

    except ValueError:
        print("Please enter a valid number.")

# Main menu of the To-Do List Manager

while True:

    print("\n========================================")
    print("          TO-DO LIST MANAGER")
    print("========================================")

    print("1. Add Task")
    print("2. Remove Task")
    print("3. View Tasks")
    print("4. Mark Task as Done")
    print("5. Search Task")
    print("6. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        add_task()

    elif choice == "2":
        remove_task()

    elif choice == "3":
        view_tasks()

    elif choice == "4":
        mark_done()

    elif choice == "5":
        search_task()

    elif choice == "6":
        print("Thank you for using To-Do List Manager!")
        break

    else:
        print("Invalid choice! Please try again.")