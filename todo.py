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


# Testing the add task function
add_task()

print("\nCurrent Tasks:", tasks)