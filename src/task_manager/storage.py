import json
from pathlib import Path

DATA_FILE = Path("task-manager.json")


def deserialize_from_string(raw_text: str) -> dict:
    data = json.loads(raw_text)
    if not isinstance(data, dict):
        raise ValueError("Expected JSON root to be an object (dictionary)")
    return data


def load_data(file_path: Path = DATA_FILE) -> tuple[dict[int, dict[str, str]], int]:
    if not file_path.exists():
        return {}, 0

    try:
        raw_text = file_path.read_text(encoding="utf-8")
        raw_data = deserialize_from_string(raw_text)
    except (OSError, ValueError, TypeError) as e:
        print(f"Warning! Couldn't load {file_path} ({e}). Starting fresh.")
        return {}, 0

    restored_data: dict[int, dict[str, str]] = {}
    max_id = 0

    for key, details in raw_data.items():
        if not isinstance(details, dict):
            continue
        try:
            task_id = int(key)
        except ValueError:
            print(f"Skipping invalid ID: {key}")
            continue

        restored_data[task_id] = {
            "Task Name": str(details.get("Task Name", "")),
            "Status": str(details.get("Status", "")),
            "Priority": str(details.get("Priority", "")),
        }
        if task_id > max_id:
            max_id = task_id

    return restored_data, max_id


def serialize_to_string(tasks: dict[int, dict[str, str]]) -> str:
    return json.dumps(tasks, indent=2)


def save_data(file_path: Path, tasks: dict[int, dict[str, str]]) -> None:
    file_path.parent.mkdir(parents=True, exist_ok=True)
    text = serialize_to_string(tasks)
    file_path.write_text(text, encoding="utf-8")