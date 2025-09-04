import json

# File to store tasks
FILE = "todo.json"

# Load existing tasks
def load_tasks():
    try:
        with open(FILE, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []

# Save tasks to file
def save_tasks(tasks):
    with open(FILE, "w") as f:
        json.dump(tasks, f, indent=4)

# Display tasks
def show_tasks(tasks):
    if not tasks:
        print("\n✅ No tasks yet!\n")
    else:
        print("\n📋 To-Do List:")
        for i, task in enumerate(tasks, 1):
            status = "✔️ Done" if task["done"] else "❌ Not Done"
            print(f"{i}. {task['task']} - {status}")
        print()

# Main function
def main():
    tasks = load_tasks()
    
    while True:
        print("\n--- To-Do List Menu ---")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Mark Task as Done")
        print("4. Delete Task")
        print("5. Exit")
        
        choice = input("Enter your choice: ")
        
        if choice == "1":
            task_name = input("Enter task: ")
            tasks.append({"task": task_name, "done": False})
            save_tasks(tasks)
            print("✅ Task added!")
        
        elif choice == "2":
            show_tasks(tasks)
        
        elif choice == "3":
            show_tasks(tasks)
            try:
                num = int(input("Enter task number to mark done: "))
                tasks[num-1]["done"] = True
                save_tasks(tasks)
                print("✔️ Task marked as done!")
            except:
                print("⚠️ Invalid choice")
        
        elif choice == "4":
            show_tasks(tasks)
            try:
                num = int(input("Enter task number to delete: "))
                tasks.pop(num-1)
                save_tasks(tasks)
                print("🗑️ Task deleted!")
            except:
                print("⚠️ Invalid choice")
        
        elif choice == "5":
            print("👋 Exiting... Goodbye!")
            break
        
        else:
            print("⚠️ Invalid option!")

if __name__ == "__main__":
    main()
