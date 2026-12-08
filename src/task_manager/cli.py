from task_manager.storage import DATA_FILE, load_data, save_data
from task_manager.task import (
    add_task,
    delete_task_by_name,
    list_tasks,
    search_tasks_by_name,
    update_tasks_by_name,
)


def handle_add(tasks: dict[int, dict[str, str]], current_id: int) -> int:
    while True:
        work = input("Enter the task you want to add: ").strip()
        priority = input("Enter the priority, high, low, mid or else: ").strip()
        current_id, entry = add_task(tasks, current_id, work, priority)
        print(f"Added {current_id}. {entry['Task Name']}, {entry['Status']}, {entry['Priority']}")

        while True:
            choice = input("[K]eep Adding, [S]top Adding: ").strip().lower()
            if choice in ("k", "s"):
                break
            print("Please enter a valid choice!")

        if choice == "s":
            break

    return current_id


def handle_view(tasks: dict[int, dict[str, str]]) -> None:
    items = list_tasks(tasks)
    if not items:
        print("No task added yet!")
        return
    for task_id, details in items:
        print(f"{task_id}. {details['Task Name']}, {details['Status']}, {details['Priority']}")


def handle_update(tasks: dict[int, dict[str, str]]) -> None:
    target_task = input("Enter the task you want to update: ").strip()
    new_status = input("Enter the new status of the task, half complete, completed or else: ").strip()
    new_priority = input("Enter the new priority of the task, high, low, mid or else: ").strip()

    changes = update_tasks_by_name(tasks, target_task, new_status, new_priority)
    if not changes:
        print("Task not found!")
        return

    for _, old_status, old_priority, updated_status, updated_priority in changes:
        print(
            f"Updated {target_task} from {old_status}, {old_priority} "
            f"to {updated_status}, {updated_priority}"
        )


def handle_delete(tasks: dict[int, dict[str, str]]) -> None:
    target_task = input("Enter the task you want to delete: ").strip()
    deleted = delete_task_by_name(tasks, target_task)
    if deleted is None:
        print("Task not found!")
        return

    task_id, details = deleted
    print(f"Deleted {task_id}. {details['Task Name']}, {details['Status']}, {details['Priority']}")


def handle_search(tasks: dict[int, dict[str, str]]) -> None:
    target_task = input("Enter the task you want to search: ").strip()
    matches = search_tasks_by_name(tasks, target_task)
    if not matches:
        print("Task not found!")
        return

    for task_id, details in matches:
        print(f"Found {task_id}. {details['Task Name']}, {details['Status']}, {details['Priority']}")


def main() -> None:
    tasks, current_id = load_data(DATA_FILE)

    while True:
        choice = input(
            "[A]dd Tasks, [V]iew Tasks, [U]pdate Tasks, [D]elete Tasks, [S]earch Tasks and [Q]uit: "
        ).strip().lower()

        if choice == "a":
            current_id = handle_add(tasks, current_id)
            save_data(DATA_FILE, tasks)
        elif choice == "v":
            handle_view(tasks)
        elif choice == "u":
            handle_update(tasks)
            save_data(DATA_FILE, tasks)
        elif choice == "d":
            handle_delete(tasks)
            save_data(DATA_FILE, tasks)
        elif choice == "s":
            handle_search(tasks)
        elif choice == "q":
            save_data(DATA_FILE, tasks)
            break
        else:
            print("Please enter a valid choice!")


if __name__ == "__main__":
    main()