from fastapi.testclient import TestClient

from app.models import TaskPriority, TaskStatus


def test_create_task_missing_title_returns_422(client: TestClient) -> None:
    response = client.post(
        "/tasks",
        json={"description": "desc", "due_date": "2099-12-31"},
    )

    assert response.status_code == 422
    assert "detail" in response.json()


def test_create_task_blank_title_returns_422(client: TestClient) -> None:
    response = client.post(
        "/tasks",
        json={"title": "   ", "due_date": "2099-12-31"},
    )

    assert response.status_code == 422
    assert "detail" in response.json()


def test_create_task_invalid_priority_returns_422(client: TestClient) -> None:
    response = client.post(
        "/tasks",
        json={
            "title": "Bad priority",
            "due_date": "2099-12-31",
            "priority": "Urgent",
        },
    )

    assert response.status_code == 422
    assert "detail" in response.json()


def test_create_task_unknown_field_returns_422(client: TestClient) -> None:
    response = client.post(
        "/tasks",
        json={
            "title": "Bad field",
            "due_date": "2099-12-31",
            "unexpected": True,
        },
    )

    assert response.status_code == 422
    assert "detail" in response.json()


def test_create_task_missing_due_date_returns_422(client: TestClient) -> None:
    response = client.post("/tasks", json={"title": "Missing due date"})

    assert response.status_code == 422
    assert "detail" in response.json()


def test_create_task_invalid_due_date_format_returns_422(client: TestClient) -> None:
    response = client.post("/tasks", json={"title": "Bad due date", "due_date": "2026-99-99"})

    assert response.status_code == 422
    assert "detail" in response.json()


def test_create_task_valid_with_due_date_returns_201(client: TestClient) -> None:
    payload = {
        "title": "New task",
        "description": "Some details",
        "due_date": "2099-12-31",
        "status": TaskStatus.IN_PROGRESS.value,
        "priority": TaskPriority.HIGH.value,
        "assignee": "Alice",
    }

    response = client.post("/tasks", json=payload)

    assert response.status_code == 201
    body = response.json()
    assert body["title"] == payload["title"]
    assert body["description"] == payload["description"]
    assert body["due_date"] == payload["due_date"]
    assert body["status"] == TaskStatus.IN_PROGRESS.value
    assert body["priority"] == TaskPriority.HIGH.value
    assert body["assignee"] == payload["assignee"]
    assert body["id"]
    assert body["created_at"]
    assert body["updated_at"]
    assert body["is_overdue"] is False


def test_create_task_past_due_non_done_escalates_priority_to_high(client: TestClient) -> None:
    response = client.post(
        "/tasks",
        json={
            "title": "Overdue task",
            "priority": TaskPriority.LOW.value,
            "due_date": "2000-01-01",
        },
    )

    assert response.status_code == 201
    body = response.json()
    assert body["priority"] == TaskPriority.HIGH.value
    assert body["is_overdue"] is True


def test_create_task_past_due_done_is_not_overdue(client: TestClient) -> None:
    response = client.post(
        "/tasks",
        json={
            "title": "Done task",
            "status": TaskStatus.DONE.value,
            "priority": TaskPriority.MEDIUM.value,
            "due_date": "2000-01-01",
        },
    )

    assert response.status_code == 201
    body = response.json()
    assert body["status"] == TaskStatus.DONE.value
    assert body["priority"] == TaskPriority.MEDIUM.value
    assert body["is_overdue"] is False


def test_list_tasks_empty_returns_200_and_empty_list(client: TestClient) -> None:
    response = client.get("/tasks")

    assert response.status_code == 200
    assert response.json() == []


def test_list_tasks_filter_by_status_no_match_returns_200_and_empty_list(
    client: TestClient,
    created_task,
) -> None:
    response = client.get(
        "/tasks",
        params={"status": TaskStatus.DONE.value},
    )

    assert response.status_code == 200
    assert response.json() == []


def test_list_tasks_overdue_true_returns_only_overdue_tasks(client: TestClient) -> None:
    client.post("/tasks", json={"title": "Overdue", "due_date": "2000-01-01"})
    client.post("/tasks", json={"title": "Not overdue", "due_date": "2099-12-31"})

    response = client.get("/tasks", params={"overdue": True})

    assert response.status_code == 200
    body = response.json()
    assert len(body) == 1
    assert body[0]["title"] == "Overdue"
    assert body[0]["is_overdue"] is True


def test_list_tasks_overdue_true_no_match_returns_200_and_empty_list(client: TestClient) -> None:
    client.post("/tasks", json={"title": "Not overdue", "due_date": "2099-12-31"})

    response = client.get("/tasks", params={"overdue": True})

    assert response.status_code == 200
    assert response.json() == []


def test_list_tasks_status_filter_still_works_with_due_date(client: TestClient) -> None:
    client.post(
        "/tasks",
        json={"title": "In progress", "due_date": "2099-12-31", "status": TaskStatus.IN_PROGRESS.value},
    )
    client.post(
        "/tasks",
        json={"title": "Done task", "due_date": "2099-12-31", "status": TaskStatus.DONE.value},
    )

    response = client.get("/tasks", params={"status": TaskStatus.IN_PROGRESS.value})

    assert response.status_code == 200
    body = response.json()
    assert len(body) == 1
    assert body[0]["title"] == "In progress"
    assert body[0]["status"] == TaskStatus.IN_PROGRESS.value


def test_list_tasks_priority_filter_still_works_with_due_date(client: TestClient) -> None:
    client.post(
        "/tasks",
        json={"title": "High task", "due_date": "2099-12-31", "priority": TaskPriority.HIGH.value},
    )
    client.post(
        "/tasks",
        json={"title": "Medium task", "due_date": "2099-12-31", "priority": TaskPriority.MEDIUM.value},
    )

    response = client.get("/tasks", params={"priority": TaskPriority.HIGH.value})

    assert response.status_code == 200
    body = response.json()
    assert len(body) == 1
    assert body[0]["title"] == "High task"
    assert body[0]["priority"] == TaskPriority.HIGH.value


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
    assert len(body) == 2
    assert {task["title"] for task in body} == {"Overdue high todo", "Overdue medium todo"}
    assert all(task["priority"] == TaskPriority.HIGH.value for task in body)
    assert all(task["is_overdue"] is True for task in body)


def test_search_matches_title_case_insensitively_and_partially(client: TestClient) -> None:
    client.post(
        "/tasks",
        json={"title": "Fix Login Page", "due_date": "2099-12-31"},
    )

    lowercase_response = client.get("/tasks", params={"search": "login"})
    uppercase_response = client.get("/tasks", params={"search": "LOGIN"})

    assert lowercase_response.status_code == 200
    assert uppercase_response.status_code == 200
    assert lowercase_response.json() == uppercase_response.json()
    assert lowercase_response.json()[0]["title"] == "Fix Login Page"


def test_search_matches_description(client: TestClient) -> None:
    client.post(
        "/tasks",
        json={"title": "Bug task", "description": "Investigate login bug", "due_date": "2099-12-31"},
    )

    response = client.get("/tasks", params={"search": "investigate"})

    assert response.status_code == 200
    body = response.json()
    assert len(body) == 1
    assert body[0]["description"] == "Investigate login bug"


def test_search_matches_assignee(client: TestClient) -> None:
    client.post(
        "/tasks",
        json={"title": "Assigned task", "assignee": "Alice Example", "due_date": "2099-12-31"},
    )

    response = client.get("/tasks", params={"search": "alice"})

    assert response.status_code == 200
    body = response.json()
    assert len(body) == 1
    assert body[0]["assignee"] == "Alice Example"


def test_search_uses_or_semantics_across_searchable_fields(client: TestClient) -> None:
    client.post(
        "/tasks",
        json={"title": "Needle in title", "due_date": "2099-12-31"},
    )
    client.post(
        "/tasks",
        json={
            "title": "Description match",
            "description": "Needle in description",
            "due_date": "2099-12-31",
        },
    )
    client.post(
        "/tasks",
        json={
            "title": "Assignee match",
            "assignee": "Needle Owner",
            "due_date": "2099-12-31",
        },
    )
    client.post(
        "/tasks",
        json={"title": "No matching field", "due_date": "2099-12-31"},
    )

    response = client.get("/tasks", params={"search": "needle"})

    assert response.status_code == 200
    assert {task["title"] for task in response.json()} == {
        "Needle in title",
        "Description match",
        "Assignee match",
    }


def test_search_returns_empty_list_when_no_match(client: TestClient) -> None:
    client.post(
        "/tasks",
        json={"title": "Alpha task", "due_date": "2099-12-31"},
    )

    response = client.get("/tasks", params={"search": "omega"})

    assert response.status_code == 200
    assert response.json() == []


def test_search_ignores_surrounding_whitespace(client: TestClient) -> None:
    client.post(
        "/tasks",
        json={"title": "Fix login flow", "due_date": "2099-12-31"},
    )

    trimmed_response = client.get("/tasks", params={"search": "login"})
    whitespace_response = client.get("/tasks", params={"search": "  login  "})

    assert trimmed_response.status_code == 200
    assert whitespace_response.status_code == 200
    assert whitespace_response.json() == trimmed_response.json()


def test_empty_and_whitespace_only_search_match_unfiltered_list(client: TestClient) -> None:
    client.post("/tasks", json={"title": "First task", "due_date": "2099-12-31"})
    client.post("/tasks", json={"title": "Second task", "due_date": "2099-12-31"})

    unfiltered_response = client.get("/tasks")
    empty_response = client.get("/tasks", params={"search": ""})
    whitespace_response = client.get("/tasks", params={"search": "   "})

    assert unfiltered_response.status_code == 200
    assert empty_response.status_code == 200
    assert whitespace_response.status_code == 200
    assert empty_response.json() == whitespace_response.json() == unfiltered_response.json()


def test_search_safely_handles_empty_optional_fields(client: TestClient) -> None:
    client.post(
        "/tasks",
        json={
            "title": "Unassigned task",
            "description": None,
            "assignee": None,
            "due_date": "2099-12-31",
        },
    )

    response = client.get("/tasks", params={"search": "missing"})

    assert response.status_code == 200
    assert response.json() == []


def test_search_combines_with_status(client: TestClient) -> None:
    client.post(
        "/tasks",
        json={"title": "Login todo", "due_date": "2099-12-31", "status": TaskStatus.TODO.value},
    )
    client.post(
        "/tasks",
        json={
            "title": "Login active",
            "due_date": "2099-12-31",
            "status": TaskStatus.IN_PROGRESS.value,
        },
    )

    response = client.get(
        "/tasks",
        params={"search": "login", "status": TaskStatus.IN_PROGRESS.value},
    )

    assert response.status_code == 200
    assert [task["title"] for task in response.json()] == ["Login active"]


def test_search_combines_with_priority(client: TestClient) -> None:
    client.post(
        "/tasks",
        json={"title": "Login medium", "due_date": "2099-12-31"},
    )
    client.post(
        "/tasks",
        json={
            "title": "Login high",
            "due_date": "2099-12-31",
            "priority": TaskPriority.HIGH.value,
        },
    )

    response = client.get(
        "/tasks",
        params={"search": "login", "priority": TaskPriority.HIGH.value},
    )

    assert response.status_code == 200
    assert [task["title"] for task in response.json()] == ["Login high"]


def test_search_combines_with_overdue(client: TestClient) -> None:
    client.post("/tasks", json={"title": "Alice overdue", "due_date": "2000-01-01"})
    client.post("/tasks", json={"title": "Alice future", "due_date": "2099-12-31"})
    client.post("/tasks", json={"title": "Bob overdue", "due_date": "2000-01-01"})

    response = client.get("/tasks", params={"search": "alice", "overdue": True})

    assert response.status_code == 200
    assert [task["title"] for task in response.json()] == ["Alice overdue"]


def test_status_and_priority_filters_combine(client: TestClient) -> None:
    client.post(
        "/tasks",
        json={
            "title": "Matching task",
            "due_date": "2099-12-31",
            "status": TaskStatus.IN_PROGRESS.value,
            "priority": TaskPriority.HIGH.value,
        },
    )
    client.post(
        "/tasks",
        json={
            "title": "Wrong priority",
            "due_date": "2099-12-31",
            "status": TaskStatus.IN_PROGRESS.value,
            "priority": TaskPriority.LOW.value,
        },
    )

    response = client.get(
        "/tasks",
        params={
            "status": TaskStatus.IN_PROGRESS.value,
            "priority": TaskPriority.HIGH.value,
        },
    )

    assert response.status_code == 200
    assert [task["title"] for task in response.json()] == ["Matching task"]


def test_status_and_overdue_filters_combine(client: TestClient) -> None:
    client.post(
        "/tasks",
        json={
            "title": "Overdue active",
            "due_date": "2000-01-01",
            "status": TaskStatus.IN_PROGRESS.value,
        },
    )
    client.post(
        "/tasks",
        json={
            "title": "Future active",
            "due_date": "2099-12-31",
            "status": TaskStatus.IN_PROGRESS.value,
        },
    )
    client.post(
        "/tasks",
        json={
            "title": "Overdue todo",
            "due_date": "2000-01-01",
            "status": TaskStatus.TODO.value,
        },
    )

    response = client.get(
        "/tasks",
        params={"status": TaskStatus.IN_PROGRESS.value, "overdue": True},
    )

    assert response.status_code == 200
    assert [task["title"] for task in response.json()] == ["Overdue active"]


def test_priority_and_overdue_filters_combine(client: TestClient) -> None:
    client.post(
        "/tasks",
        json={
            "title": "Overdue task",
            "due_date": "2000-01-01",
            "priority": TaskPriority.LOW.value,
        },
    )
    client.post(
        "/tasks",
        json={
            "title": "Future high task",
            "due_date": "2099-12-31",
            "priority": TaskPriority.HIGH.value,
        },
    )

    response = client.get(
        "/tasks",
        params={"priority": TaskPriority.HIGH.value, "overdue": True},
    )

    assert response.status_code == 200
    assert [task["title"] for task in response.json()] == ["Overdue task"]


def test_search_combines_with_status_priority_and_overdue_filters(client: TestClient) -> None:
    client.post(
        "/tasks",
        json={
            "title": "Login high overdue",
            "description": "login details",
            "due_date": "2000-01-01",
            "status": TaskStatus.IN_PROGRESS.value,
            "priority": TaskPriority.HIGH.value,
        },
    )
    client.post(
        "/tasks",
        json={
            "title": "Another login task",
            "due_date": "2099-12-31",
            "status": TaskStatus.IN_PROGRESS.value,
            "priority": TaskPriority.HIGH.value,
        },
    )
    client.post(
        "/tasks",
        json={
            "title": "Login medium overdue",
            "due_date": "2000-01-01",
            "status": TaskStatus.TODO.value,
            "priority": TaskPriority.MEDIUM.value,
        },
    )

    response = client.get(
        "/tasks",
        params={
            "search": "login",
            "status": TaskStatus.IN_PROGRESS.value,
            "priority": TaskPriority.HIGH.value,
            "overdue": True,
        },
    )

    assert response.status_code == 200
    body = response.json()
    assert len(body) == 1
    assert body[0]["title"] == "Login high overdue"


def test_status_and_priority_filters_still_combine_with_overdue(client: TestClient) -> None:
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
            "title": "Future high todo",
            "due_date": "2099-12-31",
            "status": TaskStatus.TODO.value,
            "priority": TaskPriority.HIGH.value,
        },
    )

    response = client.get(
        "/tasks",
        params={
            "status": TaskStatus.TODO.value,
            "priority": TaskPriority.HIGH.value,
            "overdue": True,
        },
    )

    assert response.status_code == 200
    body = response.json()
    assert len(body) == 1
    assert body[0]["title"] == "Overdue high todo"


def test_patch_due_date_valid_change_returns_200(client: TestClient, created_task) -> None:
    response = client.patch(
        f"/tasks/{created_task['id']}",
        json={"due_date": "2099-12-30"},
    )

    assert response.status_code == 200
    body = response.json()
    assert body["due_date"] == "2099-12-30"
    assert body["is_overdue"] is False


def test_patch_due_date_to_past_non_done_escalates_priority_to_high(client: TestClient, created_task) -> None:
    response = client.patch(
        f"/tasks/{created_task['id']}",
        json={"due_date": "2000-01-01", "priority": TaskPriority.LOW.value},
    )

    assert response.status_code == 200
    body = response.json()
    assert body["due_date"] == "2000-01-01"
    assert body["priority"] == TaskPriority.HIGH.value
    assert body["is_overdue"] is True


def test_patch_due_date_null_returns_422(client: TestClient, created_task) -> None:
    response = client.patch(
        f"/tasks/{created_task['id']}",
        json={"due_date": None},
    )

    assert response.status_code == 422
    assert "detail" in response.json()


def test_patch_due_date_invalid_format_returns_422(client: TestClient, created_task) -> None:
    response = client.patch(
        f"/tasks/{created_task['id']}",
        json={"due_date": "2026-99-99"},
    )

    assert response.status_code == 422
    assert "detail" in response.json()


def test_patch_keeps_existing_due_date_when_not_provided(client: TestClient, created_task) -> None:
    response = client.patch(
        f"/tasks/{created_task['id']}",
        json={"title": "Updated title"},
    )

    assert response.status_code == 200
    body = response.json()
    assert body["title"] == "Updated title"
    assert body["due_date"] == "2099-12-31"


def test_patch_allows_todo_to_in_progress_transition(client: TestClient) -> None:
    create_response = client.post(
        "/tasks",
        json={"title": "Todo task", "due_date": "2099-12-31"},
    )
    task_id = create_response.json()["id"]

    response = client.patch(
        f"/tasks/{task_id}",
        json={"status": TaskStatus.IN_PROGRESS.value},
    )

    assert response.status_code == 200
    assert response.json()["status"] == TaskStatus.IN_PROGRESS.value


def test_patch_allows_in_progress_to_done_transition(client: TestClient) -> None:
    create_response = client.post(
        "/tasks",
        json={
            "title": "In-progress task",
            "due_date": "2099-12-31",
            "status": TaskStatus.IN_PROGRESS.value,
        },
    )
    task_id = create_response.json()["id"]

    response = client.patch(
        f"/tasks/{task_id}",
        json={"status": TaskStatus.DONE.value},
    )

    assert response.status_code == 200
    assert response.json()["status"] == TaskStatus.DONE.value


def test_patch_allows_done_to_in_progress_transition(client: TestClient) -> None:
    create_response = client.post(
        "/tasks",
        json={"title": "Done task", "due_date": "2099-12-31", "status": TaskStatus.DONE.value},
    )
    task_id = create_response.json()["id"]

    response = client.patch(
        f"/tasks/{task_id}",
        json={"status": TaskStatus.IN_PROGRESS.value},
    )

    assert response.status_code == 200
    assert response.json()["status"] == TaskStatus.IN_PROGRESS.value


def test_patch_rejects_done_to_todo_transition(client: TestClient) -> None:
    create_response = client.post(
        "/tasks",
        json={"title": "Done task", "due_date": "2099-12-31", "status": TaskStatus.DONE.value},
    )
    task_id = create_response.json()["id"]

    response = client.patch(
        f"/tasks/{task_id}",
        json={"status": TaskStatus.TODO.value},
    )

    assert response.status_code == 422
    assert "Invalid status transition" in response.json()["detail"]


def test_get_task_by_id_not_found_returns_404_with_detail(client: TestClient) -> None:
    response = client.get("/tasks/does-not-exist")

    assert response.status_code == 404
    body = response.json()
    assert body["detail"] == "Task with id does-not-exist not found"


def test_patch_partial_update_keeps_other_fields(client: TestClient) -> None:
    created = client.post(
        "/tasks",
        json={
            "title": "Original title",
            "description": "Original description",
            "due_date": "2099-12-31",
            "status": TaskStatus.TODO.value,
            "priority": TaskPriority.MEDIUM.value,
            "assignee": "Bob",
        },
    ).json()

    response = client.patch(
        f"/tasks/{created['id']}",
        json={"title": "Updated title"},
    )

    assert response.status_code == 200
    body = response.json()
    assert body["title"] == "Updated title"
    assert body["description"] == "Original description"
    assert body["status"] == TaskStatus.TODO.value
    assert body["priority"] == TaskPriority.MEDIUM.value
    assert body["assignee"] == "Bob"


def test_patch_not_found_returns_404(client: TestClient) -> None:
    response = client.patch(
        "/tasks/does-not-exist",
        json={"title": "Updated"},
    )

    assert response.status_code == 404
    body = response.json()
    assert body["detail"] == "Task with id does-not-exist not found"


def test_patch_invalid_transition_todo_to_done_returns_422(
    client: TestClient,
    created_task,
) -> None:
    response = client.patch(
        f"/tasks/{created_task['id']}",
        json={"status": TaskStatus.DONE.value},
    )

    assert response.status_code == 422
    assert "detail" in response.json()


def test_patch_same_status_returns_422(
    client: TestClient,
    created_task,
) -> None:
    response = client.patch(
        f"/tasks/{created_task['id']}",
        json={"status": TaskStatus.TODO.value},
    )

    assert response.status_code == 422
    assert "detail" in response.json()


def test_patch_invalid_status_value_returns_422(client: TestClient) -> None:
    created_task = client.post(
        "/tasks",
        json={
            "title": "Task for patch validation",
            "due_date": "2099-12-31",
        },
    ).json()

    response = client.patch(
        f"/tasks/{created_task['id']}",
        json={"status": "Blocked"},
    )

    assert response.status_code == 422
    body = response.json()
    assert "detail" in body
    assert any(
        error.get("loc", [])[-1] == "status"
        for error in body["detail"]
    )


def test_delete_existing_returns_204_no_body(
    client: TestClient,
    created_task,
) -> None:
    response = client.delete(f"/tasks/{created_task['id']}")

    assert response.status_code == 204
    assert response.content == b""


def test_delete_missing_returns_404(client: TestClient) -> None:
    response = client.delete("/tasks/does-not-exist")

    assert response.status_code == 404
    body = response.json()
    assert body["detail"] == "Task with id does-not-exist not found"


def test_get_task_by_id_includes_due_date_and_is_overdue(client: TestClient, created_task) -> None:
    response = client.get(f"/tasks/{created_task['id']}")

    assert response.status_code == 200
    body = response.json()
    assert body["id"] == created_task["id"]
    assert body["title"] == created_task["title"]
    assert body["status"] == created_task["status"]
    assert body["due_date"] == "2099-12-31"
    assert body["is_overdue"] is False
