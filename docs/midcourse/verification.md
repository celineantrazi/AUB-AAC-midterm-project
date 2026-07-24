Baseline check:

===================== test session starts ======================
platform win32 -- Python 3.12.1, pytest-9.1.1, pluggy-1.6.0 -- C:\Users\celin\Downloads\AUB AI Assisted Coding\Task Tracker\task-tracker\backend\venv\Scripts\python.exe
cachedir: .pytest_cache
rootdir: C:\Users\celin\Downloads\AUB AI Assisted Coding\Task Tracker\task-tracker\backend
plugins: anyio-4.14.1
collected 18 items                                              

tests/test_tasks.py::test_create_task_valid_returns_201_with_full_body PASSED [  5%]
tests/test_tasks.py::test_create_task_missing_title_returns_422 PASSED [ 11%]
tests/test_tasks.py::test_create_task_blank_title_returns_422 PASSED [ 16%]
tests/test_tasks.py::test_create_task_invalid_priority_returns_422 PASSED [ 22%]
tests/test_tasks.py::test_create_task_unknown_field_returns_422 PASSED [ 27%]
tests/test_tasks.py::test_list_tasks_empty_returns_200_and_empty_list PASSED [ 33%]
tests/test_tasks.py::test_list_tasks_filter_by_status_no_match_returns_200_and_empty_list PASSED [ 38%]
tests/test_tasks.py::test_list_tasks_filter_by_priority_returns_only_matches PASSED [ 44%]
tests/test_tasks.py::test_get_task_by_id_returns_task PASSED [ 50%]
tests/test_tasks.py::test_get_task_by_id_not_found_returns_404_with_detail PASSED [ 55%]
tests/test_tasks.py::test_patch_partial_update_keeps_other_fields PASSED [ 61%]
tests/test_tasks.py::test_patch_not_found_returns_404 PASSED [ 66%]
tests/test_tasks.py::test_patch_valid_transition_todo_to_inprogress_returns_200 PASSED [ 72%]
tests/test_tasks.py::test_patch_invalid_transition_todo_to_done_returns_422 PASSED [ 77%]
tests/test_tasks.py::test_patch_same_status_returns_422 PASSED [ 83%]
tests/test_tasks.py::test_patch_invalid_status_value_returns_422 PASSED [ 88%]
tests/test_tasks.py::test_delete_existing_returns_204_no_body PASSED [ 94%]
tests/test_tasks.py::test_delete_missing_returns_404 PASSED [100%]

====================== 18 passed in 0.35s ======================

==========================================================================================================================================

