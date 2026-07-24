**Due dates + overdue filter**

**Prompt 1:**
You are a product owner writing user stories for a small development team.

Context:
I am building a Task Tracker web application with a Python/FastAPI backend and a simple web frontend.

Included features: 
- Create tasks with title, description, status (ToDo, InProgress, Done), priority (Low, Medium, High), and assignee. 
- View all tasks in a list. 
- Filter tasks by status and priority. 
- Update task details, including status. 
- Delete tasks.

I selected two scoped features to add to my existing project: 
1) Due dates + overdue filter
Expected backend work:
Add optional due_date validation. Support create/update.
Decide whether overdue is computed in the backend or UI.
Optional query filter for overdue.
Expected frontend work:
Add due date to the modal. Show due
date or overdue pill on cards. Add an
overdue filter or visual indicator.
2) Search + combined filters. 
Expected backend work:
Extend GET /tasks to support text search and combinations
such as status, priority, assignee, or tag/due-date if
implemented. 
Expected frontend work:
Add a compact filter/search bar above
the board. Keep columns visible and
preserve empty states.

Explicitly out of scope:
Do not add authentication, user accounts, multi-tenancy or per-user task lists, notifications, real-time updates, mobile app, database migration complexity, or real-time collaboration. 

Target user: 
A solo developer or small team managing work in a single shared task list.

Task:
Write 3-5 user stories per feature. Each story must include acceptance criteria. Keep the stories small, testable, and practical for my existing project. Also include one AI assumption per feature that I should check and possibly correct.

Output format: 
Return a table with columns: ID, Story, Acceptance Criteria, Notes / Assumptions.


**AI output:**
A full table with both features' user stories.

**What I edited:**
The due dates feature's user stories mention "a task can be created with or without a due date." 
Rewrite the due dates feature's user stories so that a task cant be created without a due date, and an overdue task's priority automatically gets set to high.

------------------------------------------------------------------------------------------------------------------------------------------

**Prompt 2:**
You are a senior Python backend engineer. I am extending an existing FastAPI Task Tracker REST API.

Context:
- This is an existing Task Tracker app, not a new project.
- The backend already has working task CRUD from the previous module.
- The backend uses FastAPI, Pydantic v2, and simple local storage.
- Keep the existing architecture and function names as much as possible.
- Alter only what needs to change for the Due Dates feature.
- Do not redesign the whole backend.
- Do not add authentication, database setup, Docker, microservices, or production features.

Feature to implement:
Due dates + overdue filter.

Relevant requirements:
1. Every task must have a due date.
2. A task cannot be created without a due date.
3. If the due date format is invalid, the backend rejects the request.
4. An existing task’s due date can be updated.
5. The due date cannot be removed or saved as empty.
6. A task is overdue when:
   due_date < today AND status != Done
7. Done tasks are not overdue even if their due date is in the past.
8. Overdue tasks should return an `is_overdue` value in the response.
9. Overdue tasks should automatically become High priority.
10. If a task is created with a past due date and status is not Done, save it as High priority.
11. If a task’s due date is updated to a past date and status is not Done, change its priority to High.
12. Add backend support for filtering overdue tasks using:
    GET /tasks?overdue=true

Important assumption:
- The automatic High priority rule should overwrite Low or Medium priority when the task is overdue.

============================================================
FILES TO UPDATE ONLY IF NEEDED
============================================================

Update only the existing files that are necessary for this feature.

Likely files:
- app/models.py
- app/storage.py
- app/business_rules.py
- app/api/routes/tasks.py

Do not create unrelated new files unless absolutely necessary.

============================================================
MODEL CHANGES
============================================================

Use Pydantic v2 syntax only.

In app/models.py:

1. TaskCreate
- Keep the existing fields.
- Add:
  due_date: date
- due_date must be required.
- Missing due_date should be rejected by Pydantic.
- Invalid date format should be rejected by Pydantic.
- Do not add id, created_at, or updated_at to TaskCreate.

2. TaskUpdate
- Keep all existing editable fields optional.
- Add:
  due_date: date | None = None
- Do not allow due_date to be removed or saved as empty.
- If due_date is provided as null, the backend should reject it clearly.
- Do not add id, created_at, or updated_at to TaskUpdate.

3. TaskResponse
- Keep existing response fields.
- Add:
  due_date: date
  is_overdue: bool

Use this overdue rule:
due_date < date.today() and status != TaskStatus.DONE

============================================================
BUSINESS RULE CHANGES
============================================================

In app/business_rules.py, add or update helper functions for:

1. is_task_overdue(task) or is_overdue(due_date, status)
- Returns True only when due_date is before today and status is not Done.

2. apply_overdue_priority(task)
- If task is overdue, set priority to High.
- Done tasks should not be changed to High just because their due date is in the past.

3. Keep existing status transition rules unchanged.
- Do not weaken the existing rule:
  ToDo → InProgress → Done
- Do not allow Done tasks to move backward.

============================================================
STORAGE / SERVICE CHANGES
============================================================

In app/storage.py or the existing task service/repository layer:

1. When creating a task:
- Validate/save due_date.
- Apply overdue priority before saving.
- Return TaskResponse with is_overdue.

2. When updating a task:
- Allow updating due_date to another valid date.
- Reject attempts to remove due_date or set it to null.
- Apply overdue priority after changes.
- Update updated_at if your existing app already has updated_at behavior.
- Return TaskResponse with is_overdue.

3. When retrieving tasks:
- Always calculate is_overdue consistently in the backend.
- Do not permanently store is_overdue as fixed data if it can be calculated.
- Apply overdue priority consistently before returning tasks if needed.

4. When filtering tasks:
- Add optional overdue filtering.
- If overdue=true, return only tasks where:
  due_date < today AND status != Done
- Existing status and priority filters must continue working.

============================================================
API ROUTE CHANGES
============================================================

In app/api/routes/tasks.py or the existing task route file:

Update the GET /tasks endpoint to accept:

overdue: bool | None = None

Example:
GET /tasks?overdue=true

This should return only overdue tasks.

Do not create new routes unless necessary.
Do not break existing routes.

============================================================
HARD CONSTRAINTS
============================================================

- Do not start from scratch.
- Do not rewrite unrelated code.
- Do not change existing endpoint names unless absolutely required.
- Do not add SQLAlchemy, SQLModel, Alembic, a database, or an ORM.
- Do not use Pydantic v1 syntax:
  no @validator
  no class Config
  no .dict()
- Use Pydantic v2 syntax:
  ConfigDict
  field_validator
  model_dump()
- Do not include id, created_at, or updated_at in TaskCreate or TaskUpdate.
- Do not add authentication.
- Do not add frontend code in this step.
- Do not add Docker or deployment files.
- Do not add print statements.
- Keep the code compatible with the current project structure.

Output:
- Return only the updated code for the files that must change.
- Precede each code block with the file path, for example:
  # FILE: app/models.py
  # FILE: app/business_rules.py
  # FILE: app/storage.py
  # FILE: app/api/routes/tasks.py


**AI output:**
The backend flow was reviewed before making changes so the due-date feature could be added without unnecessary refactoring. The task endpoints were found in `main.py` instead of a separate route file, so the existing API flow is being updated there while keeping the rest of the backend unchanged. Regression tests are also being added to verify the new due-date behavior, including required due dates, overdue detection, and overdue filtering.

**I accepted the output, but sent a follow-up prompt anyway to stay on the safe side.**

------------------------------------------------------------------------------------------------------------------------------------------

**Prompt 3:**
Good. Since the feature code is already applied, do NOT weaken the due_date requirement just to make old tests pass.

Now update the test suite to match the new due-dates feature contract.

Context:
- The backend now correctly requires due_date on TaskCreate.
- The 4 failing tests are old tests that create tasks without due_date.
- Those old payloads should be updated because due_date is now required.
- Missing due_date should still be tested separately as a validation failure.

Task:
Review tests/test_tasks.py and update only the outdated test payloads that are failing because they do not include due_date.

Requirements:
1. For tests that are supposed to create a valid task, add a valid due_date in ISO format:
   "2099-12-31"

2. For tests that are supposed to update a valid task, make sure the original created task includes due_date.

3. Keep or add a negative test proving that creating a task without due_date returns 422.

4. Keep or add tests for:
   - creating a task with a past due_date and status not Done sets priority to High
   - Done task with past due_date is not overdue
   - GET /tasks?overdue=true returns only overdue tasks

5. Do not remove useful existing tests unless they are truly obsolete.

6. Do not change backend feature code unless the tests reveal a real bug.

7. Do not make due_date optional.

8. Do not change the API contract.

9. Do not add database, frontend, Docker, authentication, or unrelated code.

After updating the tests, run:

cd "C:\Users\celin\Downloads\AUB AI Assisted Coding\Task Tracker\task-tracker\backend"
.\venv\Scripts\python.exe -m pytest tests/test_tasks.py

Return:
1. What test changes you made
2. The final pytest result
3. The full updated tests/test_tasks.py only

**AI output:**
The test suite was updated to match the new required due_date contract.
The changes focused only on outdated legacy payloads. Valid task creation tests now include a valid future due date, "2099-12-31", and update tests now create tasks with a due date before testing updates. The negative test for missing due_date was kept to confirm the backend correctly returns 422.
The overdue-related tests were preserved and verified, including:
Past due date + non-Done task becomes High priority.
Past due date + Done task is not overdue.
GET /tasks?overdue=true returns only overdue tasks.
One extra regression test was added to confirm that a Done task with a past due date is not marked overdue.
Final verification result:
23 passed in 1.26s

**Accepted.**

------------------------------------------------------------------------------------------------------------------------------------------

**Prompt 4:**
You are a senior Python developer writing pytest tests for an existing FastAPI Task Tracker app.

Context files:
@app/main.py
@app/models.py
@app/storage.py
@app/business_rules.py

Important context:
- This is an existing Task Tracker app. Do not start from scratch.
- The due dates feature has been added to the backend.
- TaskCreate now requires due_date.
- TaskResponse now includes due_date and is_overdue.
- A task is overdue when due_date < today AND status != Done.
- Overdue non-Done tasks automatically become High priority.
- Done tasks are not overdue even if their due_date is in the past.
- GET /tasks now supports overdue=true.
- Existing status and priority filters should still work.
- Use the existing route paths from the app.
- Do not change backend code in this step. Generate tests only.

Generate TWO files. Output only two code blocks, each preceded by:
# FILE: tests/conftest.py
# FILE: tests/test_tasks.py

============================================================
FILE 1 - tests/conftest.py
============================================================

Use:
- pytest
- fastapi.testclient.TestClient
- from app.main import app
- from app import storage

Fixtures:

1. _reset_storage autouse fixture
   - calls storage._reset() before and after each test

2. client fixture
   - returns TestClient(app)

3. created_task fixture
   - posts a valid task with due_date included:
     {
       "title": "fixture task",
       "description": "fixture description",
       "status": "ToDo",
       "priority": "Medium",
       "assignee": "Celine",
       "due_date": "2099-12-31"
     }
   - asserts status_code == 201
   - returns response JSON

============================================================
FILE 2 - tests/test_tasks.py
============================================================

Generate these named tests for the Due Dates feature:

POST /tasks due_date validation:
- test_create_task_missing_due_date_returns_422
- test_create_task_invalid_due_date_format_returns_422
- test_create_task_valid_with_due_date_returns_201
- test_create_task_past_due_non_done_escalates_priority_to_high
- test_create_task_past_due_done_is_not_overdue

GET /tasks overdue behavior:
- test_list_tasks_overdue_true_returns_only_overdue_tasks
- test_list_tasks_overdue_true_no_match_returns_200_and_empty_list
- test_list_tasks_status_filter_still_works_with_due_date
- test_list_tasks_priority_filter_still_works_with_due_date
- test_list_tasks_overdue_filter_works_with_status_and_priority

PATCH /tasks/{id} due_date update behavior:
- test_patch_due_date_valid_change_returns_200
- test_patch_due_date_to_past_non_done_escalates_priority_to_high
- test_patch_due_date_null_returns_422
- test_patch_due_date_invalid_format_returns_422
- test_patch_keeps_existing_due_date_when_not_provided

GET /tasks/{id} due_date response:
- test_get_task_by_id_includes_due_date_and_is_overdue

Hard constraints:
- Use TestClient only. Do not use AsyncClient.
- Do not mock storage. Use the real storage with the reset fixture.
- Do not call r.json() on a 204 response.
- Do not skip or rename the listed tests.
- Do not add tests unrelated to the due dates feature.
- All valid task creation payloads must include due_date.
- Use "2099-12-31" as a safe future due date.
- Use "2000-01-01" as a safe past due date.
- Missing due_date must return 422.
- Invalid due_date format must return 422.
- due_date: null on update must return 422.
- Do not make due_date optional.
- Do not weaken the backend contract to make tests pass.
- Do not add database, Docker, authentication, frontend code, or unrelated setup.
- Use the exact route paths from the app.

Output only the two files.


**AI output:**
The due-date regression tests are being generated against the current FastAPI app structure, using the real in-memory storage and existing routes.
The test suite is being focused only on the due-date feature. Old valid task payloads are being updated to include required due dates, using future dates for normal valid tasks and past dates for overdue cases. The tests also keep the real storage reset fixture so each test runs with clean data.

**I accepted the output, but sent a follow-up prompt anyway to stay on the safe side.**

------------------------------------------------------------------------------------------------------------------------------------------

**Prompt 5:**
Run pytest now to make sure the suite behaves correctly against the current implementation.


**AI output:**
The due-date regression suite is almost passing: 15 passed, 1 failed.
The failing test is:
test_list_tasks_overdue_filter_works_with_status_and_priority
The failure is caused by the test expecting an overdue task with priority=Medium to still match the priority=Medium filter. But according to the feature rule, overdue non-Done tasks are automatically changed to High priority. So a task created as Medium with a past due date becomes High before filtering.
So the backend behavior is logical. The test expectation is the part that needs to be updated.

**Prompted the AI again to fix the failing test.**

------------------------------------------------------------------------------------------------------------------------------------------

**A weak prompt rewritten into a stronger prompt:** Fix my broken test.

vs. 

**Prompt 6:**
My pytest output shows these failures: 
 
tests/test_tasks.py::test_create_task_missing_due_date_returns_422 PASSED                                                                               [  6%]
tests/test_tasks.py::test_create_task_invalid_due_date_format_returns_422 PASSED                                                                        [ 12%]
tests/test_tasks.py::test_create_task_valid_with_due_date_returns_201 PASSED                                                                            [ 18%]
tests/test_tasks.py::test_create_task_past_due_non_done_escalates_priority_to_high PASSED                                                               [ 25%]
tests/test_tasks.py::test_create_task_past_due_done_is_not_overdue PASSED                                                                               [ 31%]
tests/test_tasks.py::test_list_tasks_overdue_true_returns_only_overdue_tasks PASSED                                                                     [ 37%]
tests/test_tasks.py::test_list_tasks_overdue_true_no_match_returns_200_and_empty_list PASSED                                                            [ 43%]
tests/test_tasks.py::test_list_tasks_status_filter_still_works_with_due_date PASSED                                                                     [ 50%]
tests/test_tasks.py::test_list_tasks_priority_filter_still_works_with_due_date PASSED                                                                   [ 56%]
tests/test_tasks.py::test_list_tasks_overdue_filter_works_with_status_and_priority FAILED                                                               [ 62%]
tests/test_tasks.py::test_patch_due_date_valid_change_returns_200 PASSED                                                                                [ 68%]
tests/test_tasks.py::test_patch_due_date_to_past_non_done_escalates_priority_to_high PASSED                                                             [ 75%]
tests/test_tasks.py::test_patch_due_date_null_returns_422 PASSED                                                                                        [ 81%]
tests/test_tasks.py::test_patch_due_date_invalid_format_returns_422 PASSED                                                                              [ 87%]
tests/test_tasks.py::test_patch_keeps_existing_due_date_when_not_provided PASSED                                                                        [ 93%]
tests/test_tasks.py::test_get_task_by_id_includes_due_date_and_is_overdue PASSED                                                                        [100%]

========================================================================== FAILURES ==========================================================================
_______________________________________________ test_list_tasks_overdue_filter_works_with_status_and_priority ________________________________________________

client = <starlette.testclient.TestClient object at 0x0000019CECA999D0>

    def test_list_tasks_overdue_filter_works_with_status_and_priority(client: TestClient) -> None:
        client.post(
            "/tasks",
            json={
                "title": "Overdue high todo",
                "due_date": "2000-01-01",
                "status": TaskStatus.TODO.value,
                "priority": TaskPriority.HIGH.value,
            },
        )
        client.post(
            "/tasks",
            json={
                "title": "Overdue medium todo",
                "due_date": "2000-01-01",
                "status": TaskStatus.TODO.value,
                "priority": TaskPriority.MEDIUM.value,
            },
        )
        client.post(
            "/tasks",
            json={
                "title": "Future medium todo",
                "due_date": "2099-12-31",
                "status": TaskStatus.TODO.value,
                "priority": TaskPriority.MEDIUM.value,
            },
        )
    
        response = client.get(
            "/tasks",
            params={
                "overdue": True,
                "status": TaskStatus.TODO.value,
                "priority": TaskPriority.HIGH.value,
            },
        )
    
        assert response.status_code == 200
        body = response.json()
>       assert len(body) == 1
E       AssertionError: assert 2 == 1
E        +  where 2 = len([{'id': '814e1ebc-beb2-411c-a15d-18ab7e5316cd', 'title': 'Overdue high todo', 'description': '', 'due_date': '2000-01-01', ...}, {'id': 'c6485759-bc48-4246-b2f0-264bbac03fa3', 'title': 'Overdue medium todo', 'description': '', 'due_date': '2000-01-01', ...}])

tests\test_tasks.py:180: AssertionError
================================================================== short test summary info ===================================================================
FAILED tests/test_tasks.py::test_list_tasks_overdue_filter_works_with_status_and_priority - AssertionError: assert 2 == 1
================================================================ 1 failed, 15 passed in 1.96s ================================================================
Relevant files: 
@file:main.py 
@file:models.py 
@file:storage.py 
@file:business_rules.py 
@file:conftest.py 
@file:test_tasks.py 
 
For each failure: 
1. Identify the root cause. 
2. State explicitly whether you are fixing the TEST or the PRODUCTION CODE. 
3. Explain why in one sentence. 
4. Provide only the file(s) that need to change. 
 
Constraints: 
- Do not delete, skip, or rename any test from Prompt D1. 
- Do not add unrelated tests. 
- Do not change public route paths or model names. 
- Do not use try/except as a workaround. 
- Do not weaken assertions just to make tests pass. 
 
Output one code block per changed file, with a one-line comment at the top: 
# CHANGED: <which test or function and why>


**AI output:**
The single remaining failure was isolated to the combined overdue filter test, not the backend code.
The backend is correctly applying the overdue rule first: any overdue non-Done task is automatically escalated to High priority. Because of that, the combined filter test must expect results based on the task’s post-escalation priority, not the original priority used when the task was created.
So the fix is to update the test expectation to match the correct backend behavior, rather than changing production code.
Final verification result:
16 passed in 1.37s

**Accepted.**

------------------------------------------------------------------------------------------------------------------------------------------

**Prompt 7:**
I am working in the Module 2 Task Tracker repository for an AI-Assisted Coding course.

Current project:
- Backend: Python/FastAPI Task Tracker API.
- Frontend: vanilla HTML, CSS, and JavaScript in frontend/index.html.
- Main task fields:
  - id
  - title
  - description
  - status
  - priority
  - assignee
  - due_date
- Status values are exactly:
  - ToDo
  - InProgress
  - Done
- Priority values are exactly:
  - Low
  - Medium
  - High
- due_date is required by the backend and must be sent in YYYY-MM-DD format.

Current due-date backend behavior:
- Creating a task without due_date returns HTTP 422.
- An invalid due_date format returns HTTP 422.
- Tasks with a valid due_date can be created successfully.
- If a task is past due and its status is not Done, it is considered overdue.
- Past-due tasks that are already Done are not considered overdue.
- Overdue non-Done tasks may have their priority escalated to High by the backend.
- The API supports filtering tasks using overdue=true.
- Existing status and priority filters must continue to work alongside due dates.

Frontend goal:
Add due-date support to the existing browser-based Kanban board without breaking the current functionality.

Implement the feature in small steps.

The frontend should eventually support:
- Displaying each task’s due date on its card.
- Clearly indicating overdue tasks.
- Avoid marking Done tasks as overdue.
- Adding a required due-date field to the create-task form.
- Adding/editing due_date in the edit-task modal.
- Sending due_date in the correct YYYY-MM-DD format to the backend.
- Handling backend HTTP 422 validation errors clearly in the UI.
- Preserving due_date when updating other task fields.
- Supporting an overdue-only filter using the backend overdue=true query parameter.
- Making sure overdue filtering still works correctly with status and priority filters.
- Keeping drag-and-drop status updates working without accidentally removing or changing due_date.
- Keeping loading, empty, error, and ready states working correctly.

Workflow rules:
- Work in small steps.
- Before changing code, inspect the existing frontend structure and explain exactly what should change.
- Do not rewrite the whole file unless I explicitly ask.
- Give me only the code needed for the current step and tell me exactly where to place it.
- Do not add frameworks, build tools, auth, accounts, real-time sync, or unrelated backend features.
- Do not change the backend API unless the frontend cannot work with the existing API.
- Preserve all existing Kanban functionality.
- Treat your answer as a draft. I will inspect, run, test, and refine it.

Start with the first frontend step for due dates only.


**AI output:**
The first frontend step for the due-date feature should be small and focused, without disrupting the existing Kanban functionality.
The required changes to frontend/index.html are:
Add a required due_date field to the existing create/edit task modal.
Connect the field to JavaScript so:
Create modal accepts a due date.
Edit modal displays the task’s existing due date.
Validation errors can be shown for the field.
Include due_date in create/edit API payloads so it is always sent to the backend in YYYY-MM-DD format and preserved during edits.
Display the due date on task cards using a date badge.
Visually mark overdue tasks, while respecting the backend rule that completed (Done) tasks are not overdue.
Handle 422 due-date validation errors and display them clearly in the form.

**What I edited:**
The second point: Backend returns due_date and is_overdue
The corrected assumption: The backend already returns due_date on task payloads, rejects missing or malformed due_date with HTTP 422, and supports overdue behavior/filtering. Whether is_overdue is explicitly returned as a task field should be confirmed from the current API response/schema before the frontend relies on it.
The third point: Existing API routes
The corrected assumption: The frontend should continue using the API routes and HTTP methods already implemented in the current backend and existing frontend helpers, including the existing task create, update/drag-and-drop, and list routes. No backend route changes should be introduced for this frontend step.

==========================================================================================================================================

**Search + combined filters**

**Prompt 1:**
You are a product owner writing user stories for a small development team.

Context:
I am building a Task Tracker web application with a Python/FastAPI backend and a simple web frontend.

Included features: 
- Create tasks with title, description, status (ToDo, InProgress, Done), priority (Low, Medium, High), and assignee. 
- View all tasks in a list. 
- Filter tasks by status and priority. 
- Update task details, including status. 
- Delete tasks.

I selected two scoped features to add to my existing project: 
1) Due dates + overdue filter
Expected backend work:
Add optional due_date validation. Support create/update.
Decide whether overdue is computed in the backend or UI.
Optional query filter for overdue.
Expected frontend work:
Add due date to the modal. Show due
date or overdue pill on cards. Add an
overdue filter or visual indicator.
2) Search + combined filters. 
Expected backend work:
Extend GET /tasks to support text search and combinations
such as status, priority, assignee, or tag/due-date if
implemented. 
Expected frontend work:
Add a compact filter/search bar above
the board. Keep columns visible and
preserve empty states.

Explicitly out of scope:
Do not add authentication, user accounts, multi-tenancy or per-user task lists, notifications, real-time updates, mobile app, database migration complexity, or real-time collaboration. 

Target user: 
A solo developer or small team managing work in a single shared task list.

Task:
Write 3-5 user stories per feature. Each story must include acceptance criteria. Keep the stories small, testable, and practical for my existing project. Also include one AI assumption per feature that I should check and possibly correct.

Output format: 
Return a table with columns: ID, Story, Acceptance Criteria, Notes / Assumptions.


**AI output:**
A full table with both features' user stories.

**What I edited:**
The search filter feature's user stories mention "Search should match title and description only."  
Rewrite the search filter feature's user stories so that a search should match assignee too, and i dont want to filter tasks by assignee; search by assignee is enough.

------------------------------------------------------------------------------------------------------------------------------------------

**Prompt 2:**
You are a senior Python backend engineer. I am extending an existing FastAPI Task Tracker REST API.

Context:
- This is an existing Task Tracker app, not a new project.
- The backend already has working task CRUD from the previous modules.
- The backend uses FastAPI, Pydantic v2, and simple local storage.
- Due dates and overdue filtering are already implemented and tested.
- Existing task fields include:
  - id
  - title
  - description
  - status
  - priority
  - assignee
  - due_date
  - is_overdue in responses
- Status values are exactly:
  - ToDo
  - InProgress
  - Done
- Priority values are exactly:
  - Low
  - Medium
  - High
- Existing filters for status, priority, and overdue must continue working.
- Keep the existing architecture and function names as much as possible.
- Alter only what needs to change for the Search + Combined Filters feature.
- Do not redesign the whole backend.
- Do not add authentication, database setup, Docker, microservices, or production features.

Feature to implement:
Search + combined task filtering.

Relevant requirements:

1. Add backend support for searching tasks using a query parameter:

   GET /tasks?search=<text>

2. Search must be case-insensitive.

3. Search must use partial matching.

Example:
- search=login should match:
  - "Fix login page"
  - "LOGIN validation"
  - "Investigate login bug"

4. Search should match against these task fields:
- title
- description
- assignee

5. Optional or empty fields must be handled safely.
- description may be empty or null depending on the existing model.
- assignee may be empty, null, or represent an unassigned task.
- Searching must never crash because one of these fields is missing.

6. Leading and trailing whitespace in the search query should be ignored.

Example:

GET /tasks?search=%20login%20

should behave like:

GET /tasks?search=login

7. An empty or whitespace-only search should behave like no search filter.

Examples:

GET /tasks?search=
GET /tasks?search=%20%20%20

should return the same result set as GET /tasks, subject to any other active filters.

8. Search must work together with the existing filters:
- status
- priority
- overdue

9. Combined filters must use AND behavior between different filter types.

Example:

GET /tasks?search=login&status=InProgress&priority=High

should return only tasks that:
- match "login" in title, description, or assignee
AND
- have status InProgress
AND
- have priority High

10. Another example:

GET /tasks?search=alice&overdue=true

should return only tasks that:
- match "alice" in title, description, or assignee
AND
- are overdue according to the existing backend overdue rule

11. All supported filters must be combinable in any valid combination:

GET /tasks?search=login
GET /tasks?status=ToDo
GET /tasks?priority=High
GET /tasks?overdue=true
GET /tasks?search=login&status=ToDo
GET /tasks?search=login&priority=High
GET /tasks?search=login&overdue=true
GET /tasks?status=InProgress&priority=High
GET /tasks?status=InProgress&overdue=true
GET /tasks?priority=High&overdue=true
GET /tasks?search=login&status=InProgress&priority=High&overdue=true

12. Existing behavior must remain unchanged when no search query is provided.

GET /tasks

must continue returning tasks using the current behavior.

13. Do not duplicate filtering logic unnecessarily.
Keep filtering centralized in the existing storage/service/filtering flow where possible.

14. Do not perform search filtering separately in the frontend.
The backend must support the search query and combined filtering correctly.

============================================================
IMPORTANT EXISTING BEHAVIOR TO PRESERVE
============================================================

The following functionality is already implemented and must not be broken:

- Task CRUD
- Required due_date
- due_date validation
- is_overdue response field
- Overdue rule:
  due_date < today AND status != Done
- Overdue tasks automatically becoming High priority
- GET /tasks?overdue=true
- Existing status filtering
- Existing priority filtering
- Existing status-transition validation
- Current allowed status transitions must remain exactly as currently implemented in the project.
- Do not change status-transition rules as part of this feature.

Do not modify due-date or overdue business rules unless absolutely necessary for compatibility with combined filtering.

============================================================
FILES TO UPDATE ONLY IF NEEDED
============================================================

First inspect the existing project structure.

Update only the files actually necessary for this feature.

Likely files may include:
- app/storage.py
- app/main.py
- the existing task route file if routes are defined elsewhere
- tests/test_tasks.py

Important:
- Do not create app/api/routes/tasks.py if this project currently defines task routes in app/main.py.
- Use the existing project structure rather than inventing a new architecture.
- models.py and business_rules.py should not need changes unless the existing implementation genuinely requires them.

Do not create unrelated new files.

============================================================
SEARCH LOGIC
============================================================

Implement search using the existing task objects.

Recommended behavior:

1. Normalize the query:
- Strip leading/trailing whitespace.
- Compare using case-insensitive matching.

Conceptually:

normalized_search = search.strip().lower()

2. A task matches the search if the normalized search text appears in at least one of:

- task.title
- task.description
- task.assignee

Conceptually:

search_match =
    search in title
    OR search in description
    OR search in assignee

Search fields use OR behavior with each other.

Example:

search=alice

matches a task if:
- title contains alice
OR
- description contains alice
OR
- assignee contains alice

3. Different filter categories use AND behavior.

Conceptually:

search_match
AND status_match
AND priority_match
AND overdue_match

Only apply a condition when that filter was actually supplied.

4. Handle None safely.

Do not call .lower() directly on a None value.

Use safe normalization based on the existing field types.

5. Do not use regex unless the existing project already does so.
Simple case-insensitive substring matching is sufficient.

============================================================
COMBINED FILTER LOGIC
============================================================

The filtering flow should support these optional inputs together:

- search
- status
- priority
- overdue

Each supplied filter narrows the result set.

Conceptual behavior:

Start with all tasks.

If search is provided and non-empty:
    keep tasks matching search.

If status is provided:
    keep tasks matching status.

If priority is provided:
    keep tasks matching priority.

If overdue is provided:
    apply the existing overdue filter behavior.

Return the final filtered result.

Do not make the filters mutually exclusive.

Do not use elif logic that causes one filter to prevent another from being applied.

For example, avoid logic like:

if status:
    ...
elif priority:
    ...
elif overdue:
    ...

because that prevents combined filters.

Instead, each active filter should be applied independently.

============================================================
API ROUTE CHANGES
============================================================

Update the existing GET /tasks endpoint to accept:

search: str | None = None

while preserving the existing optional parameters for:
- status
- priority
- overdue

Conceptually:

GET /tasks(
    search: str | None = None,
    status: ... = None,
    priority: ... = None,
    overdue: bool | None = None
)

Use the existing project's actual type annotations and route structure.

Do not unnecessarily rename existing parameters.

Examples that must work:

GET /tasks?search=login

GET /tasks?search=login&status=InProgress

GET /tasks?search=login&priority=High

GET /tasks?search=login&overdue=true

GET /tasks?search=login&status=InProgress&priority=High&overdue=true

============================================================
STORAGE / SERVICE CHANGES
============================================================

In app/storage.py or the existing storage/service layer:

1. Extend the existing task listing/filtering function rather than creating a parallel task-listing implementation.

2. Add optional search support.

3. Preserve the current:
- status filter
- priority filter
- overdue filter

4. Make all filters work together.

5. Do not mutate tasks merely because they are being searched.

6. Preserve the existing overdue-priority behavior exactly as currently implemented.

7. Return tasks using the same response structure currently used by GET /tasks.

============================================================
TEST REQUIREMENTS
============================================================

Update tests/test_tasks.py with focused tests for Search + Combined Filters.

Do not delete or weaken existing tests.

Add tests covering at least:

1. Search by title
- Create a task with a unique word in the title.
- GET /tasks?search=<word>
- Confirm the matching task is returned.

2. Search by description
- Confirm a partial description match works.

3. Search by assignee
- Confirm searching an assignee returns the correct task.

4. Case-insensitive search
Example:
- Task title: "Fix Login Page"
- search=login
- search=LOGIN
- both should match.

5. Partial matching
Example:
- title: "Authentication Bug"
- search=auth
- should match.

6. Search with no match
- Return HTTP 200.
- Return an empty list.

7. Whitespace handling
- search=" login "
- should behave like search="login".

8. Empty/whitespace-only search
- Should behave like no search filter.

9. Search + status
- Only tasks matching both should be returned.

10. Search + priority
- Only tasks matching both should be returned.

11. Search + overdue=true
- Only tasks matching both the search and overdue condition should be returned.

12. Status + priority
- Confirm existing filters still combine correctly.

13. Status + priority + overdue
- Confirm all supplied filters are applied together.

14. Search + status + priority + overdue
- Confirm all four filters combine using AND behavior.

15. Search safely handles unassigned/empty optional fields.
- No server error should occur.

16. Existing no-filter behavior still works:
GET /tasks
- Should continue returning the normal task list.

============================================================
HARD CONSTRAINTS
============================================================

- Do not start from scratch.
- Inspect the existing implementation before editing.
- Do not rewrite unrelated code.
- Do not redesign the architecture.
- Do not change existing endpoint names.
- Do not create unnecessary routes.
- Do not add SQLAlchemy, SQLModel, Alembic, a database, or an ORM.
- Do not add authentication.
- Do not add frontend code in this step.
- Do not add Docker or deployment files.
- Do not add print statements.
- Do not change the existing due-date behavior.
- Do not change the existing overdue behavior.
- Do not change the current status-transition rules.
- Do not duplicate existing filtering logic unnecessarily.
- Keep the implementation compatible with the current project structure.
- Use Pydantic v2 syntax wherever Pydantic changes are actually necessary.
- Do not use Pydantic v1 syntax:
  - no @validator
  - no class Config
  - no .dict()
- Prefer:
  - ConfigDict
  - field_validator
  - model_dump()

============================================================
WORKFLOW
============================================================

Before making changes:

1. Inspect the existing GET /tasks route.
2. Inspect the existing storage/list/filter function.
3. Identify how status, priority, and overdue filters currently work.
4. Identify the smallest integration point for search.
5. Confirm whether combined filters already use AND semantics or whether that needs fixing.

Then implement only the necessary changes.

After implementation:

1. Run the complete existing backend test suite.
2. Report the exact number of tests passed.
3. Do not claim success unless all tests pass.
4. Clearly identify any pre-existing test failures separately from failures introduced by this feature.

============================================================
OUTPUT
============================================================

Return only the updated code for files that must change.

Precede each code block with the file path, for example:

# FILE: app/storage.py

# FILE: app/main.py

# FILE: tests/test_tasks.py

Do not return unchanged files.
Do not return the entire project.


**AI output:**
The backend flow was reviewed before making changes so the search and combined-filter feature could be added without unnecessary refactoring. The task listing logic was found in the existing backend flow, so GET /tasks was extended to support search, status, priority, and overdue query parameters while keeping the rest of the backend structure unchanged. Regression tests were also added to verify the new behavior, including case-insensitive partial search across title, description, and assignee, whitespace handling, empty-search behavior, and correct AND-combination of search with the existing filters.

**I accepted the output, but sent a follow-up prompt anyway to stay on the safe side.**

------------------------------------------------------------------------------------------------------------------------------------------

**Prompt 3:**
Good. Since the Search + Combined Filters feature code is already applied, do NOT weaken or remove the new search/filter behavior just to make outdated tests pass.

Now update the test suite to match the new Search + Combined Filters feature contract.

Context:
- The backend now correctly supports search through:
  GET /tasks?search=<text>
- Search is case-insensitive.
- Search uses partial substring matching.
- Search checks:
  - title
  - description
  - assignee
- Search uses OR behavior across those searchable fields.
- Existing filters remain supported:
  - status
  - priority
  - overdue
- Different filter categories combine using AND semantics.
- Empty or whitespace-only search behaves like no search filter.
- Existing due-date, overdue, priority escalation, and status-transition behavior must remain unchanged.
- Any old tests that assume filters are mutually exclusive, or that do not reflect the new combined-filter contract, should be updated rather than weakening the implementation.

Task:
Review tests/test_tasks.py and update only the tests that are outdated or incomplete for the Search + Combined Filters feature.

============================================================
REQUIREMENTS
============================================================

1. Keep all useful existing tests.

Do not remove or weaken existing CRUD, due-date, overdue, priority, or status-transition tests unless they are genuinely obsolete.

2. Add or preserve a test for search by title.

Example:
- Create a task with title:
  "Fix Login Page"
- Request:
  GET /tasks?search=login
- Confirm the task is returned.

3. Add or preserve a test for search by description.

Example:
- Description contains:
  "authentication issue"
- search=auth
- Confirm it matches.

4. Add or preserve a test for search by assignee.

Example:
- assignee="Alice"
- search=alice
- Confirm the task is returned.

5. Test case-insensitive search.

Example:
- title="Fix Login Page"

Both:
  search=login
  search=LOGIN

should match.

6. Test partial substring matching.

Example:
- title="Authentication Bug"
- search=auth

should match.

7. Test no-match behavior.

GET /tasks?search=nonexistentvalue

should return:
- HTTP 200
- []

8. Test leading and trailing whitespace.

Example:

GET /tasks?search=%20login%20

should behave like:

GET /tasks?search=login

9. Test empty search.

GET /tasks?search=

should behave like GET /tasks, subject to any other active filters.

10. Test whitespace-only search.

GET /tasks?search=%20%20%20

should behave like no search filter.

11. Test search safely handles empty or optional fields.

Create tasks where:
- description is empty or absent if allowed by the current model
- assignee is empty/unassigned if allowed

Search must not cause a 500 error.

12. Test Search + Status.

Example:

GET /tasks?search=login&status=InProgress

Only tasks satisfying BOTH conditions should be returned.

13. Test Search + Priority.

Example:

GET /tasks?search=login&priority=High

Only tasks satisfying BOTH conditions should be returned.

14. Test Search + Overdue.

Example:

GET /tasks?search=login&overdue=true

Only tasks that:
- match the search
AND
- are overdue

should be returned.

15. Test Status + Priority.

Example:

GET /tasks?status=InProgress&priority=High

Only tasks matching BOTH should be returned.

16. Test Status + Overdue.

Example:

GET /tasks?status=InProgress&overdue=true

Only tasks matching BOTH should be returned.

17. Test Priority + Overdue.

Example:

GET /tasks?priority=High&overdue=true

Only tasks matching BOTH should be returned.

18. Test Status + Priority + Overdue.

Confirm all three filters combine using AND semantics.

19. Test all four filters together.

Example:

GET /tasks?search=login&status=InProgress&priority=High&overdue=true

Every returned task must:

- match "login" in:
  title OR description OR assignee

AND

- have status InProgress

AND

- have priority High

AND

- be overdue

20. Make sure search fields use OR semantics internally.

For one search query, a task should match if the text appears in:

title
OR description
OR assignee

It should NOT be required to appear in all three fields.

21. Make sure different filters use AND semantics.

The implementation/tests must NOT treat filters as mutually exclusive.

Do not preserve outdated expectations based on logic such as:

if status:
    ...
elif priority:
    ...
elif overdue:
    ...

Each supplied filter should narrow the result set.

22. Keep existing no-filter behavior tested.

GET /tasks

should continue returning the normal task list.

23. Keep existing due-date tests working.

Do not weaken or remove tests for:
- required due_date
- invalid due_date
- overdue behavior
- automatic High priority
- Done tasks not being overdue
- overdue=true filtering

24. Keep existing status-transition tests working.

Current intended transitions remain:

Allowed:
- ToDo -> InProgress
- InProgress -> Done
- Done -> InProgress

Rejected:
- Done -> ToDo

Do not change these rules as part of Search + Combined Filters testing.

25. Do not change backend feature code unless the tests reveal a real implementation bug.

26. Do not change the API contract.

27. Do not add frontend code.

28. Do not add a database, ORM, SQLAlchemy, SQLModel, Alembic, Docker, authentication, or unrelated code.

29. Do not change task models merely to make tests easier.

30. Use valid task payloads that satisfy the current API contract.

When creating valid tasks in tests:
- include due_date because it is required
- use valid enum values
- use appropriate future/past dates depending on what the test needs

For ordinary non-overdue test data, use a safe future date such as:

"2099-12-31"

For overdue test data, use a clearly past date such as:

"2000-01-01"

============================================================
IMPORTANT TEST DATA NOTE
============================================================

Be careful with the automatic overdue priority rule.

A past-due non-Done task automatically becomes High priority.

Therefore, when testing combinations involving:

priority=Low
or
priority=Medium

do not accidentally use a past due date unless the test specifically intends to verify priority escalation.

Build test data deliberately so each filter condition is isolated and unambiguous.

============================================================
AFTER UPDATING THE TESTS
============================================================

Run:

cd "C:\Users\celin\Downloads\AUB AI Assisted Coding\Task Tracker\task-tracker\backend"
.\venv\Scripts\python.exe -m pytest tests/test_tasks.py

Do not claim success unless the complete tests/test_tasks.py suite passes.

If a test fails:

1. Determine whether the test is outdated or whether it exposed a real backend bug.
2. Do not modify backend code merely to satisfy an incorrect test.
3. Clearly explain any real backend bug before changing feature code.

============================================================
RETURN
============================================================

Return:

1. What test changes you made

2. Any outdated test assumptions you corrected

3. The final pytest result, including:
   - exact number passed
   - exact number failed

4. The full updated tests/test_tasks.py only

Do not return unchanged backend files.
Do not return the entire project.


**AI output:**
The Search + Combined Filters test suite update is complete and successful. 
What changed
Only tests/test_tasks.py was updated.
Added explicit tests proving search uses OR semantics across:
title
description
assignee
Added direct transition tests for:
ToDo → InProgress
InProgress → Done
Kept all existing tests for:
search
combined filters
due dates
overdue behavior
automatic High priority
status transitions
No tests were removed or weakened, and no backend code was changed.
Final test result: 36 passed, 0 failed.

**Accepted.**

------------------------------------------------------------------------------------------------------------------------------------------

**Prompt 4:**
You are a senior Python developer writing pytest tests for an existing FastAPI Task Tracker app.

Context files:
@app/main.py
@app/models.py
@app/storage.py
@app/business_rules.py

Important context:
- This is an existing Task Tracker app. Do not start from scratch.
- The Search + Combined Filters feature has been added to the backend.
- GET /tasks now supports:
  - search
  - status
  - priority
  - overdue
- Search is case-insensitive.
- Search uses partial substring matching.
- Search checks:
  - title
  - description
  - assignee
- Search uses OR semantics across searchable fields:
  title OR description OR assignee.
- Different filter categories use AND semantics:
  search AND status AND priority AND overdue.
- Leading/trailing whitespace in search is ignored.
- Empty or whitespace-only search behaves like no search filter.
- Existing due-date and overdue behavior remains unchanged.
- TaskCreate still requires due_date.
- A task is overdue when:
  due_date < today AND status != Done
- Overdue non-Done tasks automatically become High priority.
- Done tasks are not overdue even if their due_date is in the past.
- Existing status-transition rules remain unchanged.
- Use the existing route paths from the app.
- Do not change backend code in this step. Generate tests only.

Generate TWO files.

Output only two code blocks, each preceded by:

# FILE: tests/conftest.py

# FILE: tests/test_tasks.py

============================================================
FILE 1 - tests/conftest.py
============================================================

Use:
- pytest
- fastapi.testclient.TestClient
- from app.main import app
- from app import storage

Fixtures:

1. _reset_storage autouse fixture
- calls storage._reset() before and after each test

2. client fixture
- returns TestClient(app)

3. created_task fixture
- posts a valid task with:
  {
    "title": "fixture task",
    "description": "fixture description",
    "status": "ToDo",
    "priority": "Medium",
    "assignee": "Celine",
    "due_date": "2099-12-31"
  }
- asserts status_code == 201
- returns response JSON

============================================================
FILE 2 - tests/test_tasks.py
============================================================

Generate these named tests for the Search + Combined Filters feature.

============================================================
SEARCH BEHAVIOR
============================================================

- test_search_matches_title
- test_search_matches_description
- test_search_matches_assignee
- test_search_is_case_insensitive
- test_search_supports_partial_matches
- test_search_no_match_returns_200_and_empty_list
- test_search_trims_leading_and_trailing_whitespace
- test_search_empty_string_behaves_like_no_search
- test_search_whitespace_only_behaves_like_no_search
- test_search_handles_empty_optional_fields_safely
- test_search_uses_or_semantics_across_title_description_assignee

Expected behavior:

1. Search by title
- Create a task with a unique word in the title.
- GET /tasks?search=<word>
- Confirm the matching task is returned.

2. Search by description
- Confirm a partial description match works.

3. Search by assignee
- Confirm an assignee match works.

4. Case-insensitive search
Example:
- title = "Fix Login Page"
- search=login
- search=LOGIN
- both should return the task.

5. Partial match
Example:
- title = "Authentication Bug"
- search=auth
- should return the task.

6. No match
- GET /tasks?search=nonexistentvalue
- response status must be 200
- response body must be []

7. Whitespace trimming
- search=" login "
- must behave like search="login"

8. Empty search
- GET /tasks?search=
- must behave like GET /tasks

9. Whitespace-only search
- GET /tasks?search=%20%20%20
- must behave like GET /tasks

10. Optional fields
- Create tasks with empty or absent description/assignee if the current model allows it.
- Search must not raise a 500 error.

11. OR semantics
Create separate tasks where the same search term appears only in:
- title
- description
- assignee

A single search query must return all matching tasks.

============================================================
COMBINED FILTER BEHAVIOR
============================================================

Generate these named tests:

- test_search_and_status_filters_combine
- test_search_and_priority_filters_combine
- test_search_and_overdue_filters_combine
- test_status_and_priority_filters_combine
- test_status_and_overdue_filters_combine
- test_priority_and_overdue_filters_combine
- test_status_priority_and_overdue_filters_combine
- test_search_status_priority_and_overdue_filters_combine

Expected behavior:

1. Search + Status

GET /tasks?search=login&status=InProgress

Only tasks that:
- match "login" in title OR description OR assignee
AND
- have status InProgress

should be returned.

2. Search + Priority

GET /tasks?search=login&priority=High

Only tasks satisfying both conditions should be returned.

3. Search + Overdue

GET /tasks?search=login&overdue=true

Only tasks that:
- match the search
AND
- are overdue

should be returned.

4. Status + Priority

GET /tasks?status=InProgress&priority=High

Only tasks satisfying both conditions should be returned.

5. Status + Overdue

GET /tasks?status=InProgress&overdue=true

Only tasks satisfying both conditions should be returned.

6. Priority + Overdue

GET /tasks?priority=High&overdue=true

Only tasks satisfying both conditions should be returned.

7. Status + Priority + Overdue

Only tasks matching all three conditions should be returned.

8. Search + Status + Priority + Overdue

GET /tasks?search=login&status=InProgress&priority=High&overdue=true

Every returned task must:
- match "login" in title OR description OR assignee
AND
- have status InProgress
AND
- have priority High
AND
- be overdue

============================================================
EXISTING FILTER REGRESSION COVERAGE
============================================================

Generate these named tests:

- test_list_tasks_status_filter_still_works
- test_list_tasks_priority_filter_still_works
- test_list_tasks_overdue_filter_still_works
- test_list_tasks_without_filters_returns_all_tasks

Expected behavior:

- Existing status filtering still works independently.
- Existing priority filtering still works independently.
- Existing overdue filtering still works independently.
- GET /tasks with no filters still returns the normal full task list.

============================================================
IMPORTANT TEST DATA RULES
============================================================

All valid task creation payloads must include due_date.

Use:

Future date:
"2099-12-31"

Past date:
"2000-01-01"

Be careful with automatic overdue priority escalation:

- Any non-Done task with:
  due_date = "2000-01-01"

  automatically becomes:
  priority = "High"

Therefore:

- Do not create an overdue task with priority Low or Medium and then expect it to stay Low or Medium.
- When testing priority=Low or priority=Medium filters, use future due dates.
- When testing overdue=true + priority=High, using a past non-Done task is appropriate.
- Design each test so it cannot pass accidentally because of overdue priority escalation.

============================================================
SEARCH SEMANTICS
============================================================

Search must use:

title match
OR description match
OR assignee match

Do not write tests that incorrectly require the term to appear in all three fields.

Example:

search=alice

A task should match if "alice" appears only in assignee.

============================================================
FILTER SEMANTICS
============================================================

Different filter categories must combine with AND logic.

Conceptually:

search_match
AND status_match
AND priority_match
AND overdue_match

Only active filters should narrow the result set.

Do not write tests based on mutually exclusive filtering such as:

if status:
    ...
elif priority:
    ...
elif overdue:
    ...

Each supplied filter must be applied independently.

============================================================
HARD CONSTRAINTS
============================================================

- Use TestClient only.
- Do not use AsyncClient.
- Do not mock storage.
- Use the real storage with the reset fixture.
- Do not change backend implementation code.
- Do not skip or rename the listed tests.
- Do not remove useful existing tests.
- All valid task creation payloads must include due_date.
- Do not weaken due_date requirements.
- Do not change overdue behavior.
- Do not change automatic High-priority escalation.
- Do not change TaskStatus or TaskPriority enums.
- Do not change status-transition rules.
- Do not change API route names.
- Do not add database, ORM, SQLAlchemy, SQLModel, Alembic, Docker, authentication, frontend code, or unrelated setup.
- Do not call response.json() on a 204 response.
- Use the exact route paths from the current app.
- Prefer checking returned task IDs/titles rather than relying on unstable list ordering unless ordering is part of the existing contract.
- Tests should be deterministic and independent.

============================================================
AFTER GENERATING THE TESTS
============================================================

The generated tests should be runnable with:

cd "C:\Users\celin\Downloads\AUB AI Assisted Coding\Task Tracker\task-tracker\backend"

.\venv\Scripts\python.exe -m pytest tests/test_tasks.py

The test suite should verify:

- search by title
- search by description
- search by assignee
- case-insensitive search
- partial matching
- OR semantics across searchable fields
- whitespace handling
- empty search handling
- no-match behavior
- safe optional-field handling
- search + status
- search + priority
- search + overdue
- status + priority
- status + overdue
- priority + overdue
- status + priority + overdue
- search + status + priority + overdue
- existing filters still work independently
- GET /tasks without filters still works

============================================================
OUTPUT
============================================================

Output only these two files:

# FILE: tests/conftest.py


**AI output:**
The test suite now thoroughly covers the **Search + Combined Filters** feature while preserving all existing due-date, overdue, priority-escalation, and status-transition behavior. It verifies case-insensitive partial search across title, description, and assignee, OR semantics within searchable fields, AND semantics across search/status/priority/overdue filters, whitespace and empty-search handling, safe optional fields, all major filter combinations, no-filter behavior, due-date validation and updates, overdue rules, priority escalation, and valid/invalid status transitions. The shared fixtures reset real storage between tests and create valid tasks with required due dates, keeping the suite deterministic and aligned with the current API contract.

**I accepted the output, but sent a follow-up prompt anyway to stay on the safe side.**

------------------------------------------------------------------------------------------------------------------------------------------

**Prompt 5:**
Run pytest now to make sure the Search + Combined Filters suite behaves correctly against the current implementation.

Context:
- Search + Combined Filters backend code is already implemented.
- Search is case-insensitive.
- Search supports partial substring matching.
- Search checks title, description, and assignee.
- Search uses OR semantics across searchable fields.
- Different filter categories use AND semantics:
  search AND status AND priority AND overdue.
- Empty or whitespace-only search behaves like no search filter.
- Existing due-date, overdue, priority-escalation, and status-transition rules must remain unchanged.
- Overdue non-Done tasks automatically become High priority.
- Do not weaken backend behavior just to make a failing test pass.

Run:

cd "C:\Users\celin\Downloads\AUB AI Assisted Coding\Task Tracker\task-tracker\backend"
.\venv\Scripts\python.exe -m pytest

If all tests pass:
- Report the exact number passed and failed.
- Confirm there are no regressions.

If any test fails:
1. Identify the exact failing test.
2. Show the expected result versus the actual result.
3. Determine whether:
   - the backend implementation is wrong, or
   - the test expectation is wrong/outdated.
4. Check the failure against the Search + Combined Filters contract before changing anything.

Important rules when diagnosing failures:

- A search match requires the query to appear in:
  title OR description OR assignee.

- Different filters must combine using AND semantics.

For example:

GET /tasks?search=login&status=InProgress&priority=High&overdue=true

must return only tasks that:
- match "login" in title OR description OR assignee
AND
- have status InProgress
AND
- have priority High
AND
- are overdue.

- Do not expect an overdue non-Done task created with Low or Medium priority to remain Low or Medium.
  The existing business rule automatically escalates overdue non-Done tasks to High priority before filtering.

Example:
If a test creates:

{
  "priority": "Medium",
  "due_date": "2000-01-01",
  "status": "InProgress"
}

the saved task becomes:

priority = "High"

Therefore:

GET /tasks?priority=Medium&overdue=true

should NOT return that task.

A test expecting it to remain Medium would be incorrect.

- Empty search and whitespace-only search should behave like no search filter.

- A search with no matches should return:
  HTTP 200
  []

- Status, priority, and overdue filters must still work independently.

- Search + status, search + priority, search + overdue, and all multi-filter combinations must narrow the result using AND semantics.

- Existing due-date and overdue rules must not be changed to satisfy search tests.

- Existing status-transition rules must not be changed.

Current intended transitions:

Allowed:
- ToDo -> InProgress
- InProgress -> Done
- Done -> InProgress

Rejected:
- Done -> ToDo

Do not change any code immediately when a test fails.

First return:

1. Final pytest summary:
   - passed
   - failed

2. Exact failing test names, if any.

3. For each failure:
   - what the test expected
   - what actually happened
   - whether the backend or the test is incorrect
   - why, based on the feature contract

4. The smallest recommended fix.

Do not modify backend code unless the failure proves there is a real implementation bug.
Do not modify correct business rules merely to satisfy an incorrect test.


**AI output:**
Final pytest summary:
- Passed: **36**
- Failed: **0**
- Command: `.\venv\Scripts\python.exe -m pytest`
- Result: **No regressions detected.**

All Search + Combined Filters, due-date, overdue escalation, and status-transition tests passed. No code changes are needed.

**Accepted.**

------------------------------------------------------------------------------------------------------------------------------------------

**Prompt 6:**
I am working in the Module 2 Task Tracker repository for an AI-Assisted Coding course.

Current project:
- Backend: Python/FastAPI Task Tracker API.
- Frontend: vanilla HTML, CSS, and JavaScript in frontend/index.html.
- Main task fields:
  - id
  - title
  - description
  - status
  - priority
  - assignee
  - due_date
  - is_overdue in backend responses
- Status values are exactly:
  - ToDo
  - InProgress
  - Done
- Priority values are exactly:
  - Low
  - Medium
  - High

Current backend behavior:
- GET /tasks supports these optional query parameters:
  - search
  - status
  - priority
  - overdue
- Search is case-insensitive.
- Search uses partial substring matching.
- Search checks:
  - title
  - description
  - assignee
- Search uses OR semantics across searchable fields:
  title OR description OR assignee.
- Leading/trailing whitespace in search is ignored.
- Empty or whitespace-only search behaves like no search filter.
- Different filter categories combine using AND semantics:
  search AND status AND priority AND overdue.
- Existing due-date and overdue behavior is already implemented and tested.
- due_date remains required when creating tasks.
- overdue=true returns only overdue non-Done tasks.
- Existing status and priority filters work correctly.
- The backend is the source of truth for filtering.

Frontend goal:
Add Search + Combined Filters support to the existing browser-based Kanban board without breaking current functionality.

Implement the feature in small steps.

The frontend should eventually support:
- A search input for filtering tasks by title, description, or assignee through the backend.
- Search that updates the board using the backend search query parameter.
- Status filtering.
- Priority filtering.
- The existing overdue-only filter.
- Combining search, status, priority, and overdue filters together.
- Building the request query string correctly from all active filters.
- Preserving AND semantics between filter categories by sending all active filters together to the backend.
- Treating an empty or whitespace-only search as no search filter.
- Avoiding duplicate frontend filtering when the backend already handles filtering.
- Keeping loading, empty, error, and ready states working correctly.
- Keeping create/edit task behavior working.
- Keeping drag-and-drop status updates working.
- Preserving due_date and overdue behavior.
- Refreshing the currently filtered board correctly after create, edit, or drag-and-drop operations.

Important filter behavior:

Search fields use OR semantics on the backend:
- title matches
OR
- description matches
OR
- assignee matches

Different filters use AND semantics:

search
AND status
AND priority
AND overdue

Example:

GET /tasks?search=login&status=InProgress&priority=High&overdue=true

should return only tasks that:
- match "login" in title OR description OR assignee
AND
- have status InProgress
AND
- have priority High
AND
- are overdue.

Frontend responsibilities:
- Do not reimplement this filtering logic locally.
- Build and send the correct query parameters to the backend.
- Render exactly the task list returned by the backend.

Workflow rules:
- Work in small steps.
- Before changing code, inspect the existing frontend structure and explain exactly what should change.
- Inspect the existing fetchTasks() or equivalent shared task-loading function first.
- Inspect any current overdue, status, or priority filter UI/state before adding new controls.
- Reuse the existing task-loading path instead of creating a separate search-fetch implementation.
- Do not rewrite the whole file unless I explicitly ask.
- Give me only the code needed for the current step and tell me exactly where to place it.
- Do not add frameworks, build tools, auth, accounts, real-time sync, or unrelated backend features.
- Do not change the backend API.
- Do not duplicate backend filtering logic in JavaScript.
- Preserve all existing Kanban functionality.
- Treat your answer as a draft. I will inspect, run, test, and refine it.

Start with the first frontend step for Search + Combined Filters only.

For the first step:
- Inspect the current task-loading/filter flow.
- Identify whether status, priority, and overdue filter controls/state already exist.
- Add only the smallest necessary search/filter UI and shared filter state needed for the next steps.
- Do not implement unrelated UI changes.
- Do not rewrite the board renderer.
- Explain the exact integration point before making changes.


**AI output:**
The first frontend step for **Search + Combined Filters** has been added to `frontend/index.html`. The UI now includes a search box, status and priority selectors using the exact backend enum values, and the existing overdue-only checkbox, along with responsive toolbar styling and JavaScript references for each control. A shared `activeFilters.search` value was also added to the existing filter state. The implementation correctly reuses the current `fetchTasks()` and `buildTaskQueryString()` flow, but this step is intentionally incomplete: the controls do not yet have event listeners, and the search value is not yet included in API requests, so existing board behavior remains unchanged.

**I accepted the output, but sent a follow-up prompt anyway to stay on the safe side.**