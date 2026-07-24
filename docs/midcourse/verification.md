**Baseline check:**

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

**Behavior contract before refactor:**

## Full Behavior Contract

### Backend

1. **Task creation**

   * Creating a valid task returns `201 Created`.
   * A task requires a non-empty `title`.
   * A task requires a valid `due_date`.
   * Missing `due_date` returns `422`.
   * Invalid due-date format returns `422`.
   * Invalid priority values return `422`.
   * Unknown/unexpected request fields return `422`.
   * Created tasks return an `id`, `created_at`, and `updated_at`.

2. **Task fields**

   * Tasks support:

     * `title`
     * `description`
     * `status`
     * `priority`
     * `assignee`
     * `due_date`
     * `is_overdue`
   * Valid statuses are:

     * `ToDo`
     * `InProgress`
     * `Done`
   * Valid priorities are:

     * `Low`
     * `Medium`
     * `High`

3. **Due-date and overdue behavior**

   * A task is overdue when:

     * its `due_date` is before today, and
     * its status is not `Done`.
   * An overdue non-Done task automatically has priority `High`.
   * A past-due `Done` task is not considered overdue.
   * `is_overdue` must accurately reflect the task’s current state.
   * Changing a due date must recalculate overdue status.
   * Setting a task’s due date to the past while it is not Done must escalate priority to `High`.
   * `due_date` cannot be set to `null`.
   * Invalid due-date updates return `422`.
   * Updating other fields without supplying `due_date` must preserve the existing due date.

4. **Task listing**

   * `GET /tasks` returns `200`.
   * When no tasks exist, it returns an empty list.
   * All tasks can be listed without filters.

5. **Get task by ID**

   * An existing task can be retrieved by ID.
   * The returned task includes all expected fields, including `due_date` and `is_overdue`.
   * A nonexistent task ID returns `404` with the correct error detail.

6. **Task updates**

   * `PATCH /tasks/{id}` supports partial updates.
   * Fields not included in the PATCH request remain unchanged.
   * Updating a nonexistent task returns `404`.
   * Invalid field values return `422`.

7. **Status transitions**

   * `ToDo → InProgress` is allowed.
   * `InProgress → Done` is allowed.
   * `Done → InProgress` is allowed.
   * `Done → ToDo` is rejected.
   * `ToDo → Done` is rejected.
   * Updating a task to the same status is rejected.
   * Invalid status values return `422`.
   * Invalid transitions return a clear `"Invalid status transition"` error.

8. **Task deletion**

   * Deleting an existing task returns `204 No Content`.
   * A successful delete returns no response body.
   * Deleting a nonexistent task returns `404`.

9. **Search**

   * Search works across:

     * title
     * description
     * assignee
   * Search is case-insensitive.
   * Search supports partial matches.
   * A match in any searchable field is enough for the task to match.
   * Search safely handles empty/null optional fields.
   * Search terms with surrounding whitespace are trimmed.
   * Empty or whitespace-only search behaves like no search filter.
   * No matches return `200` with an empty list.

10. **Status filtering**

    * Tasks can be filtered by status.
    * Only tasks with the requested status are returned.
    * No matching tasks return an empty list.

11. **Priority filtering**

    * Tasks can be filtered by priority.
    * Only tasks with the requested effective priority are returned.
    * Overdue tasks whose priority was escalated to `High` must match a `High` priority filter.

12. **Overdue filtering**

    * `overdue=true` returns only overdue tasks.
    * Done tasks with past due dates are excluded.
    * If no overdue tasks match, an empty list is returned.

13. **Combined filtering**

    * Different filter categories combine using **AND** logic.
    * Search can combine with status.
    * Search can combine with priority.
    * Search can combine with overdue.
    * Status and priority can combine.
    * Status and overdue can combine.
    * Priority and overdue can combine.
    * Search + status + priority + overdue can all be applied together.
    * A task is returned only when it satisfies all active filter categories.

---

## Frontend

14. **Kanban board**

    * Tasks display in the correct column based on status:

      * To Do
      * In Progress
      * Done
    * Tasks received from the backend are rendered correctly.

15. **Task creation**

    * The user can open the create-task form/modal.
    * Required fields are enforced.
    * Due date is required.
    * Invalid or missing due dates show a clear validation error.
    * Valid task creation sends the correct `POST /tasks` payload.
    * Successful creation refreshes the board.
    * The newly created task appears in the correct column.

16. **Task editing**

    * The user can open an existing task for editing.
    * Existing values are pre-populated.
    * The due date is pre-populated correctly.
    * Only changed fields need to be sent in the PATCH request.
    * Editing one field must not unintentionally overwrite unchanged fields.
    * Successful edits refresh the task board.

17. **Due-date display**

    * Every task displays its due date.
    * Due dates remain visible after creating, editing, filtering, and moving tasks.

18. **Overdue display**

    * A task displays an `Overdue` badge only when `is_overdue === true`.
    * Future tasks do not show the overdue badge.
    * Past-due Done tasks do not show the overdue badge.
    * The frontend uses the backend-provided `is_overdue` value rather than independently changing business rules.

19. **Priority display**

    * The displayed priority matches the backend response.
    * Overdue tasks escalated to `High` display as High priority.

20. **Search UI**

    * A search input is available.
    * Search works by title, description, or assignee through the backend.
    * Search input is debounced before sending requests.
    * Search text is trimmed.
    * Clearing search restores the unfiltered result set.
    * The frontend does not perform separate local filtering that conflicts with the backend.

21. **Status filter UI**

    * The user can filter tasks by status.
    * Changing the status filter refreshes tasks from the backend.
    * Clearing the filter restores all matching tasks.

22. **Priority filter UI**

    * The user can filter tasks by priority.
    * Changing the priority filter refreshes tasks from the backend.
    * Clearing the filter restores all matching tasks.

23. **Overdue filter UI**

    * The user can toggle overdue-only filtering.
    * Enabling it shows only overdue tasks.
    * Disabling it restores tasks according to the other active filters.

24. **Combined frontend filters**

    * Search, status, priority, and overdue filters can all be active together.
    * The frontend sends all active filters in one `GET /tasks` request.
    * Empty/inactive filters are omitted from the query string.
    * Results displayed on the board exactly match the backend-filtered response.

25. **Centralized task loading**

    * Task loading uses a single shared fetch flow.
    * Creating, editing, dragging, and changing filters all refresh through the same backend-backed task loader.
    * The backend remains the source of truth.

26. **Drag-and-drop**

    * Tasks can be moved only through allowed status transitions.
    * Allowed moves persist through `PATCH /tasks/{id}`.
    * Invalid moves are rejected.
    * When a transition fails, the task returns to its previous state/position.
    * The user sees the existing error message for a prohibited transition.
    * After a successful move, the board refreshes from the backend.
    * If the moved task no longer matches active filters, it disappears from the current filtered view.

27. **Error handling**

    * Backend validation errors are shown clearly to the user.
    * `422` errors do not silently fail.
    * Invalid status transitions show an appropriate message.
    * Failed requests do not leave the UI in an incorrect state.

28. **Loading and empty states**

    * A loading state is shown while tasks are being fetched.
    * An appropriate empty state is shown when no tasks match the current filters.
    * An appropriate error state is shown if task loading fails.

29. **Behavior preservation**

    * Adding search/filter features must not break:

      * task creation
      * task editing
      * task deletion
      * due dates
      * overdue behavior
      * priority escalation
      * drag-and-drop
      * allowed status transitions
      * rejected status transitions
      * task rendering

30. **Verification contract**

    * All backend automated tests must pass.
    * Current expected backend result: **50 collected, 50 passed, 0 failed**.
    * Frontend behavior must also be manually checked for:

      * create
      * edit
      * search
      * each individual filter
      * combined filters
      * due-date display
      * overdue badge
      * drag-and-drop
      * invalid transitions


**Full behavior contract completed.**

Backend:
- 50 tests collected
- 50 passed
- 0 failed

Frontend manually verified:
- Create
- Edit
- Delete
- Due-date display
- Overdue behavior
- Priority escalation
- Search
- Status filter
- Priority filter
- Overdue filter
- Combined filters
- Drag-and-drop
- Allowed transitions
- Rejected transitions
- Empty states

Result: PASS

==========================================================================================================================================

**Behavior contract after refactor:**

# Updated Full Behavior Contract

## 1. Backend Task Creation

* Valid task creation returns `201 Created`.
* `title` is required and cannot be blank.
* `due_date` is required.
* Missing or invalid `due_date` returns `422`.
* Invalid priority/status values return `422`.
* Unknown request fields return `422`.
* Created tasks include:

  * `id`
  * `title`
  * `description`
  * `status`
  * `priority`
  * `assignee`
  * `due_date`
  * `is_overdue`
  * `created_at`
  * `updated_at`

## 2. Due Dates and Overdue Rules

* A task is overdue when:

  * `due_date` is before today, and
  * status is not `Done`.
* An overdue non-Done task automatically has `High` priority.
* A past-due Done task is not overdue.
* `is_overdue` always reflects the current backend state.
* Changing a due date recalculates overdue status.
* `due_date` cannot be set to `null`.
* Updating unrelated fields preserves the existing due date.

## 3. Task Retrieval

* `GET /tasks` returns all matching tasks.
* No tasks returns `200` with an empty list.
* `GET /tasks/{id}` returns the correct task.
* A nonexistent task returns `404`.

## 4. Task Updates

* `PATCH /tasks/{id}` supports partial updates.
* Fields not included in the PATCH remain unchanged.
* Invalid updates return the proper validation error.
* Updating a nonexistent task returns `404`.

## 5. Status Transitions

Allowed:

```text
ToDo → InProgress
InProgress → Done
Done → InProgress
```

Rejected:

```text
ToDo → Done
Done → ToDo
Same status → same status
```

* Invalid transitions return `422`.
* Invalid status values return `422`.

## 6. Task Deletion

* Existing tasks can be deleted.
* Successful deletion returns `204 No Content`.
* Deleting a nonexistent task returns `404`.

## 7. Search

* Search matches:

  * title
  * description
  * assignee
* Search is case-insensitive.
* Partial matches work.
* Search uses OR logic across searchable fields.
* Surrounding whitespace is ignored.
* Empty or whitespace-only search behaves like no search.
* No match returns an empty list.

## 8. Filters

Tasks can be filtered by:

* Status
* Priority
* Overdue status

Each filter works independently.

## 9. Combined Filters

Different filter categories combine using **AND logic**.

Supported combinations include:

```text
Search + Status
Search + Priority
Search + Overdue
Status + Priority
Status + Overdue
Priority + Overdue
Search + Status + Priority + Overdue
```

Only tasks matching all active filters are returned.

---

# Frontend Behavior Contract

## 10. Kanban Board

* Tasks appear in the correct column:

  * To Do
  * In Progress
  * Done
* Task rendering continues to use backend data as the source of truth.

## 11. Modernized UI

* The Task Tracker interface has an updated, modernized visual appearance.
* Styling changes must not alter application functionality.
* Existing forms, cards, buttons, filters, and task actions remain usable.
* The layout remains readable and visually consistent.

## 12. Filter Toolbar Layout

The filter area contains:

```text
Search
Status
Priority
Overdue
New Task
```

* Search, Status, Priority, and Overdue controls remain visually aligned.
* The Overdue filter is positioned in the updated toolbar/layout associated with the `New Task` area.
* The Overdue filter remains on the same visual level as the other filtering controls and search bar.
* The UI remains responsive and usable after repositioning the Overdue control.

## 13. Overdue Filter Appearance

* The Overdue filter visually matches the other filter controls.
* Its height matches the Search, Status, and Priority controls.
* Alignment, padding, and sizing remain visually consistent with the toolbar.
* Changing its appearance does not change its filtering behavior.

## 14. Task Creation

* `New Task` still opens the task creation interface.
* Valid task creation works normally.
* Due date remains required.
* Successful creation refreshes the board.
* The new task appears in the appropriate column.

## 15. Task Editing

* Existing tasks can still be edited.
* Existing values are correctly pre-filled.
* Due date remains visible and editable.
* Only changed fields need to be sent.
* Unchanged values are preserved.

## 16. Due-Date Display

* Due dates remain visible on task cards.
* Styling changes must not hide or remove due-date information.

## 17. Overdue Display

* The `Overdue` badge appears only when:

```text
is_overdue === true
```

* Future tasks do not show the badge.
* Past-due Done tasks do not show the badge.
* UI refactoring must not change overdue business logic.

## 18. Search UI

* Search remains functional after the visual refactor.
* Search continues to query the backend.
* Search remains debounced.
* Clearing search restores the appropriate result set.

## 19. Status Filter UI

* Status filtering remains functional.
* Changing status refreshes backend results correctly.

## 20. Priority Filter UI

* Priority filtering remains functional.
* Changing priority refreshes backend results correctly.

## 21. Overdue Filter UI

* The repositioned/resized Overdue filter still functions exactly as before.
* Enabling it displays only overdue tasks.
* Disabling it removes only the overdue restriction while preserving other active filters.

## 22. Combined Frontend Filters

Search, Status, Priority, and Overdue can still be used together.

For example:

```text
Search = login
Status = InProgress
Priority = High
Overdue = checked
```

Only tasks matching all four criteria appear.

The visual refactor must not change query-building or filtering semantics.

## 23. Drag-and-Drop

* Allowed task moves continue to work.
* Invalid transitions remain rejected.
* Successful moves persist to the backend.
* Failed moves restore the task appropriately.
* Active filters are respected after moving a task.

## 24. Error Handling

* Validation errors remain visible.
* Invalid transitions continue to show an appropriate error.
* Backend failures do not leave the UI in an incorrect state.

## 25. Empty and Loading States

* Loading behavior remains functional.
* Empty filtered results display the correct empty state.
* Styling changes must not break these states.

---

# Refactor-Specific Contract

The refactor affected approximately:

```text
frontend/index.html
lines 7–521
```

The intended changes were:

### Prompt 1

> Modernize the look, move the overdue filter under New Task and keep it in level with the rest of the filters and search bar.

Contract:

* The UI looks more modern.
* The Overdue control is repositioned as requested.
* It remains visually aligned with the Search, Status, and Priority controls.
* `New Task` remains fully functional.
* No filtering or task-management behavior changes.

### Prompt 2

> Make the overdue filter's height match the rest of the filters.

Contract:

* The Overdue control has the same visual height as the other filter controls.
* Only presentation/layout changes.
* No backend requests, filter logic, or application behavior changes.

---

# Regression Contract

After this refactor, all previous functionality must remain intact:

```text
Create tasks
Edit tasks
Delete tasks
Due-date validation
Overdue calculation
Priority escalation
Search
Status filtering
Priority filtering
Overdue filtering
Combined filters
Drag-and-drop
Allowed transitions
Rejected transitions
Error handling
Empty/loading states
```


Full behavior contract completed.

Backend:
- 50 tests collected
- 50 passed
- 0 failed

Frontend manually verified:
- Create
- Edit
- Delete
- Due-date display
- Overdue behavior
- Priority escalation
- Search
- Status filter
- Priority filter
- Overdue filter
- Combined filters
- Drag-and-drop
- Allowed transitions
- Rejected transitions
- Empty states

Result: PASS

==========================================================================================================================================

**Break Test evidence for Due dates + overdue filter**
Break test for validate_due_date_not_null in **Due dates + overdue filter** feature
before breaking: 16 passed in 1.37s
after breaking:
tests/test_tasks.py::test_patch_due_date_null_returns_422 FAILED                                                                                      [ 81%]
======================================================================== FAILURES ==========================================================================
__________________________________________________________ test_patch_due_date_null_returns_422 ____________________________________________________________

    def test_patch_due_date_null_returns_422(client: TestClient, created_task) -> None:
>       response = client.patch(
            f"/tasks/{created_task['id']}",
            json={"due_date": None},
        )
================================================================ short test summary info ===================================================================
FAILED tests/test_tasks.py::test_patch_due_date_null_returns_422 - TypeError: '<' not supported between instances of 'NoneType' and 'datetime.date'
============================================================== 1 failed, 15 passed in 3.82s ================================================================
after restoring: 16 passed in 0.99s

==========================================================================================================================================

**Break Test evidence for Search + combined filters**
Break test for test_empty_and_whitespace_only_search_match_unfiltered_list in **Search + combined filters** feature 
before breaking: 36 passed in 0.82s 
after breaking:
tests/test_tasks.py::test_search_ignores_surrounding_whitespace FAILED                                                                         [ 44%]
tests/test_tasks.py::test_empty_and_whitespace_only_search_match_unfiltered_list FAILED                                                        [ 47%]
===================================================================== FAILURES ======================================================================
____________________________________________________ test_search_ignores_surrounding_whitespace _____________________________________________________

client = <starlette.testclient.TestClient object at 0x00000236F0632A80>

    def test_search_ignores_surrounding_whitespace(client: TestClient) -> None:
        client.post(
            "/tasks",
            json={"title": "Fix login flow", "due_date": "2099-12-31"},
        )
    
        trimmed_response = client.get("/tasks", params={"search": "login"})
        whitespace_response = client.get("/tasks", params={"search": "  login  "})
    
        assert trimmed_response.status_code == 200
        assert whitespace_response.status_code == 200
>       assert whitespace_response.json() == trimmed_response.json()
E       AssertionError: assert [] == [{'id': '2ae0...-12-31', ...}]
E         
E         Right contains one more item: {'id': '2ae08c57-f82f-4e09-96b4-31e29de8579a', 'title': 'Fix login flow', 'description': '', 'due_date': '2099-12-31', ...}
E         
E         Full diff:
E         + []
E         - [
E         -     {...
E         
E         ...Full output truncated (12 lines hidden), use '-vv' to show

tests\test_tasks.py:288: AssertionError
____________________________________________ test_empty_and_whitespace_only_search_match_unfiltered_list ____________________________________________

client = <starlette.testclient.TestClient object at 0x00000236F06653D0>

    def test_empty_and_whitespace_only_search_match_unfiltered_list(client: TestClient) -> None:
        client.post("/tasks", json={"title": "First task", "due_date": "2099-12-31"})
        client.post("/tasks", json={"title": "Second task", "due_date": "2099-12-31"})
    
        unfiltered_response = client.get("/tasks")
        empty_response = client.get("/tasks", params={"search": ""})
        whitespace_response = client.get("/tasks", params={"search": "   "})
    
        assert unfiltered_response.status_code == 200
        assert empty_response.status_code == 200
        assert whitespace_response.status_code == 200
>       assert empty_response.json() == whitespace_response.json() == unfiltered_response.json()
E       AssertionError: assert [{'id': '5882...-12-31', ...}] == []
E         
E         Left contains 2 more items, first extra item: {'id': '588208cf-6395-41ad-b477-afef281e63c4', 'title': 'First task', 'description': '', 'due_date': '2099-12-31', ...}
E         
E         Full diff:
E         - []
E         
E         
E         ...Full output truncated (26 lines hidden), use '-vv' to show

tests\test_tasks.py:302: AssertionError
============================================================== short test summary info ==============================================================
FAILED tests/test_tasks.py::test_search_ignores_surrounding_whitespace - AssertionError: assert [] == [{'id': '2ae0...-12-31', ...}]
FAILED tests/test_tasks.py::test_empty_and_whitespace_only_search_match_unfiltered_list - AssertionError: assert [{'id': '5882...-12-31', ...}] == []
=========================================================== 2 failed, 34 passed in 1.56s ============================================================
after restoring: 36 passed in 0.81s