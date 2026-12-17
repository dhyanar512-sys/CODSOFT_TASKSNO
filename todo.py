import json
import os

FILE_NAME = "tasks.json"

# Load saved tasks
def load_tasks():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []

# Save tasks
def save_tasks():
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)

tasks = load_tasks()

while True:
    print("\n===== TO-DO LIST APPLICATION =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Complete Task")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        task = input("Enter your task: ")
        tasks.append({"name": task, "completed": False})
        save_tasks()
        print("Task added successfully!")

    elif choice == "2":
        if not tasks:
            print("No tasks available.")
        else:
            for i, task in enumerate(tasks, start=1):
                status = "Completed" if task["completed"] else "Pending"
                print(f"{i}. {task['name']} - {status}")

    elif choice == "3":
        try:
            number = int(input("Enter task number to update: "))
            if 1 <= number <= len(tasks):
                new_task = input("Enter new task: ")
                tasks[number - 1]["name"] = new_task
                save_tasks()
                print("Task updated successfully!")
            else:
                print("Invalid task number.")
        except ValueError:
            print("Enter a valid number.")

    elif choice == "4":
        try:
            number = int(input("Enter task number to delete: "))
            if 1 <= number <= len(tasks):
                tasks.pop(number - 1)
                save_tasks()
                print("Task deleted successfully!")
            else:
                print("Invalid task number.")
        except ValueError:
            print("Enter a valid number.")

    elif choice == "5":
        try:
            number = int(input("Enter task number to complete: "))
            if 1 <= number <= len(tasks):
                tasks[number - 1]["completed"] = True
                save_tasks()
                print("Task completed successfully!")
            else:
                print("Invalid task number.")
        except ValueError:
            print("Enter a valid number.")

    elif choice == "6":
        print("Thank you for using To-Do List!")
        break

    else:
        print("Invalid choice. Try again.")
        