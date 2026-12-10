import datetime
import json
from pathlib import Path

#  define the file path OUTSIDE functions
BASE_DIR = Path(__file__).resolve().parent
JSON_FILE = BASE_DIR / "Task Manager.json"


# define a function to add tasks, it should have two parameters for the list and the dictionery since we're using the main function in this code
def add_task(tasks):
# coverts to string to be JSON  serializable
    now = datetime.datetime.now().isoformat()

    identification = input("Enter task identification/name: ").title()
    description = input("Enter task description: ").title()

    try:
        status = input("Enter the status (True/False): ")
    except ValueError:
        print("Enter only True or False\n")

# converts the status into a boolean value
    status = status.lower() == "true"
    created_at = now
    updated_at = now

# Create a new task dictionary with the supplied values.
    new_task = {
        "id": identification,
        "description": description,
        "status": "Done" if status else "in Progress",
        "created_at": created_at,
        "updated_at": updated_at,
    }

    tasks.append(new_task)
    print("\nTask added Successfully!\n")

# adds the data to the json file
    with open('Task Manager.json', 'w') as f:
# this tells json.dump to fall back to string for unsupported types
        json.dump(tasks, f, indent=4, default=str)

def view_task(tasks):
# loads the data from the json file into the tasks variable
    with open("Task Manager.json", "r") as f:
        tasks = json.load(f)
    if not tasks:
        print("\nNo tasks available, add tasks.\n")

    for index, item in enumerate (tasks, start=1):
        identification = item.get("id")
        description = item.get("description")
        status = item.get("status")
        created_at = item.get("created_at")
        updated_at = item.get("updated_at")
        print(f"{index}. {identification} | {description} | {status}| created: {created_at} | updated: {updated_at}")

def update_task(tasks):
    view_task(tasks)
    if not tasks:
        print("\nNo tasks available, add tasks\n")
    update = input("\nChoose a task you want to update (Enter a number only): ")

# Check if the choice is a digit and falls within range
    if update.isdigit() and 1 <= int(update) <= len(tasks):  
# Subtract 1 because list indices start from index 0
        with open("Task Manager.json", "r") as f:
            tasks = json.load(f)
            selected_task = tasks[int(update) - 1]
            edit = input("Is the task complete (True/False): ").strip().lower()

        

            if edit == "true": 
                selected_task["status"] = "Done"
                print("Task status updated!")
            else: 
                selected_task["status"] = "in Progress"

        with open("Task Manager.json", "w") as f:
            json.dump(tasks, f)
    else:
        print(f"Task {update} not found, Enter a valid number")

def delete_task(tasks):
    view_task(tasks)
    if not tasks:
        print("\nNo tasks available, add tasks\n")

    delete = input("\nChoose a task you want to delete: ")
 
# Check if the choice is a digit and falls within range
    if delete.isdigit() and 1 <= int(delete) <= len(tasks):  
# Subtract 1 because list indices start from index 0
        delete_task = tasks[int(delete) - 1]
        tasks.remove(delete_task)

        with open("Task Manager.json", "w") as f:
            json.dump(tasks, f, indent=4)
        print("Task Removed Successfully")
    else:
        print(f"Task {delete} not found, Enter a valid number")

def main():

    tasks = []
    with open("Task Manager.json", "r") as f:
        tasks = json.load(f)

    while True:
        print(f"\n========TASK MANAGER========\n")
        print("1. Add task")
        print("2. View task")
        print("3. Update task")
        print("4. Delete task")
        print("5. Quit\n")

        try:
            choice = int(input("Select a number from 1 - 5: "))

        except ValueError:
            print("Enter a number.\n")

        if choice == 1:
            add_task(tasks)

        elif choice == 2:
            view_task(tasks)

        elif choice == 3:
            update_task(tasks)

        elif choice == 4:
            delete_task(tasks)

        elif choice == 5:
            print("Task Manager Closed!")
            break

if __name__ == "__main__":    
    main()