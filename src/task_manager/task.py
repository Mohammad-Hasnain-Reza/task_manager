def add_task(
    tasks: dict[int, dict[str, str]],
    current_id: int,
    name: str,
    priority: str,
    status: str = "Not started Yet",
) -> tuple[int, dict[str, str]]:
    next_id = current_id + 1
    entry = {
        "Task Name": name.strip(),
        "Status": status.strip(),
        "Priority": priority.strip(),
    }
    tasks[next_id] = entry
    return next_id, entry


def list_tasks(tasks: dict[int, dict[str, str]]) -> list[tuple[int, dict[str, str]]]:
    return list(tasks.items())


def update_tasks_by_name(
    tasks: dict[int, dict[str, str]],
    target_name: str,
    new_status: str,
    new_priority: str,
) -> list[tuple[int, str, str, str, str]]:
    cleaned_name = target_name.strip()
    changes: list[tuple[int, str, str, str, str]] = []

    for task_id, details in tasks.items():
        if details["Task Name"] == cleaned_name:
            old_status = details["Status"]
            old_priority = details["Priority"]
            details["Status"] = new_status.strip()
            details["Priority"] = new_priority.strip()
            changes.append((task_id, old_status, old_priority, details["Status"], details["Priority"]))

    return changes


def delete_task_by_name(
    tasks: dict[int, dict[str, str]],
    target_name: str,
) -> tuple[int, dict[str, str]] | None:
    cleaned_name = target_name.strip()

    for task_id, details in list(tasks.items()):
        if details["Task Name"] == cleaned_name:
            removed = tasks.pop(task_id)
            return task_id, removed

    return None


def search_tasks_by_name(
    tasks: dict[int, dict[str, str]],
    target_name: str,
) -> list[tuple[int, dict[str, str]]]:
    cleaned_name = target_name.strip()
    return [
        (task_id, details)
        for task_id, details in tasks.items()
        if details["Task Name"] == cleaned_name
    ]