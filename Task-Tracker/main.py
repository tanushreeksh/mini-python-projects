import json

with open("task_data.json", "r") as f:
    data = json.load(f)


def save_tasks():
    with open("task_data.json", "w", encoding = "utf-8") as f:
        json.dump(data, f , indent = 4)


def add_task(title, status = "pending"):
    data["tasks"].append({"title" : title, "status" : status})
    save_tasks()
    print(f"\nAdded - {title} \nStatus - {status}")


def display_tasks():
    if not data["tasks"]:
        print("\nNo tasks found!")
        return
    
    for t, task in enumerate(data["tasks"], start = 1):
        print(f"{t}: {task["title"]} - {task["status"]}")


def update_task(index, updated_status):
    data["tasks"][index]["status"] = updated_status
    save_tasks()
    print("\nUpdated successfully!")


def delete_task(index):
    data["tasks"].pop(index)
    save_tasks()
    print("Task Deleted!")


def display_by_status(status):
    filter_status = status.lower()
    filter_task= [task for task in data["tasks"] if task['status'] == filter_status]

    if not filter_task:
        print(f"\nNo {filter_status} tasks found!")

    print(f"\n{filter_status.capitalize()} Tasks...")
    for t, task in enumerate(filter_task, start = 1):
            print(f"{t}: {task["title"]}")

    
def main_menu():
    print("Task Tracker CLI Application...")

    while True:
        print("\n------- Menu -------")
        print("1. View tasks")
        print("2. Add new task")
        print("3. Update task")
        print("4. Delete task")
        print("5. Filter tasks by status")
        print("6. Exit")


        choice = input("\nWhat you want to do? (enter choice between 1-6): ").strip()

        # view tasks
        if choice == "1":
            display_tasks()

        # add new task
        elif choice == "2":
            title = input("\nEnter new task: ").strip().capitalize()
            status = input("Enter task status (pending / in progress / completed): ").strip().lower()

            if not status:
                status = "pending"

            add_task(title, status)

        # update task
        elif choice == "3":
            display_tasks()

            index = input("\nEnter task num to update: ").strip()
            updated_status = input("Update status (pending / in progress / completed): ").strip().lower()

            update_task(index, updated_status)

        # delete task
        elif choice == "4":
            display_tasks()

            index = input("\nEnter task num to delete: ").strip()

            recheck_choice = input("Are you sure you want to delete this task? (enter either y/n : )").strip().lower()

            if recheck_choice == 'y':
                delete_task()
            else:
                print("Deletion cancelled!")

        # filter tasks by status
        elif choice == "5":
            status = status = input("Enter status to filter (completed / in progress / pending): ").strip().lower()
            display_by_status()

        elif choice == "6":
            print("Exiting...!")
            break

        else:
            print("\nInvalid choice. Please enter a number from 1 to 6.")



if __name__ == "__main__":
    main_menu()