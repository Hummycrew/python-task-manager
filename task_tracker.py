import json

TASKS_FILE = "tasks.json"


def save_tasks(tasks):
    with open(TASKS_FILE, "w") as f:
        json.dump(tasks, f, indent=4)


def load_tasks():
    try:
        with open(TASKS_FILE, "r") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def add_task(tasks):
    name = input("Task name: ").strip()
    deadline = input("Deadline: ").strip()

    if not name:
        print("Task name cannot be empty.")
        return

    task = {
        "name": name,
        "deadline": deadline,
        "status": "pending"
    }

    tasks.append(task)
    save_tasks(tasks)
    print(f"Task added: {name} — Due: {deadline}")


def view_tasks(tasks):
    if not tasks:
        print("No tasks yet.")
        return

    for i, task in enumerate(tasks, start=1):
        print(f'{i}. {task["name"]} — Due: {task["deadline"]} — Status: {task["status"]}')


def update_task_status(tasks):
    if not tasks:
        print("No tasks to update.")
        return

    view_tasks(tasks)

    try:
        task_num = int(input("Enter task number to update: "))
    except ValueError:
        print("Please enter a valid number.")
        return

    if task_num < 1 or task_num > len(tasks):
        print("Invalid task number.")
        return

    print("Select new status:")
    print("1. pending")
    print("2. in progress")
    print("3. complete")

    choice = input("Choice: ").strip()

    if choice == "1":
        new_status = "pending"
    elif choice == "2":
        new_status = "in progress"
    elif choice == "3":
        new_status = "complete"
    else:
        print("Invalid status choice.")
        return

    tasks[task_num - 1]["status"] = new_status
    save_tasks(tasks)

    print("Task updated successfully.")


def main():
    tasks = load_tasks()

    while True:
        print("\n--- Task Manager ---")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task Status")
        print("4. Exit")

        choice = input("Select an option: ").strip()

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            update_task_status(tasks)
        elif choice == "4":
            print("Goodbye.")
            break
        else:
            print("Invalid option. Try again.")


if __name__ == "__main__":
    main()
    
