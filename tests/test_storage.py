from task_manager.storage import load_data, save_data


def test_save_and_load_round_trip(tmp_path):
    file_path = tmp_path / "tasks.json"
    sample_tasks = {
        1: {
            "Task Name": "Finish Week 3 setup",
            "Status": "Not started Yet",
            "Priority": "high",
        }
    }

    save_data(file_path, sample_tasks)
    loaded_tasks, max_id = load_data(file_path)

    assert loaded_tasks == sample_tasks
    assert max_id == 1


def test_load_missing_file_returns_empty(tmp_path):
    missing_file = tmp_path / "does_not_exist.json"
    tasks, max_id = load_data(missing_file)

    assert tasks == {}
    assert max_id == 0