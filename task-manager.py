
import json
import os

FILE = "tasks.json"

def load_tasks():
    if os.path.exists(FILE):
        with open(FILE, "r") as file:
            return json.load(file)
    return []

def save_tasks():
    with open(FILE, "w") as file:
        json.dump(tasks, file, indent=4)

tasks = load_tasks()

while True:
    print("\n===== PYTHON TASK MANAGER =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Complete Task")
    print("4. Delete Task")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        task = input("Enter task name: ")
        tasks.append({"name": task, "completed": False})
        save_tasks()
        print("Task added successfully!")

    elif choice == "2":
        if not tasks:
            print("No tasks available.")
        else:
            for i, task in enumerate(tasks, 1):
                status = "Completed" if task["completed"] else "Pending"
                print(f"{i}. {task['name']} - {status}")

    elif choice == "3":
        for i, task in enumerate(tasks, 1):
            print(f"{i}. {task['name']}")

        try:
            number = int(input("Enter task number: "))
            tasks[number - 1]["completed"] = True
            save_tasks()
            print("Task completed!")
        except (ValueError, IndexError):
            print("Invalid task number!")

    elif choice == "4":
        for i, task in enumerate(tasks, 1):
            print(f"{i}. {task['name']}")

        try:
            number = int(input("Enter task number to delete: "))
            tasks.pop(number - 1)
            save_tasks()
            print("Task deleted!")
        except (ValueError, IndexError):
            print("Invalid task number!")

    elif choice == "5":
        print("Thank you for using Task Manager!")
        break

    else:
        print("Invalid choice!")
