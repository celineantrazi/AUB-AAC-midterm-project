# Personal AI Coding Playbook

## 1. When I reach for AI first

* For planning a feature, I reach for **ChatGPT** first. During this course, it helped me turn the Task Tracker requirements into user stories, compare architecture options, write an ADR, and prepare clearer prompts before I started coding.

* For implementing a new feature, I reach for **GitHub Copilot** first because it works directly beside my code. I used it for the first feature across the backend, frontend, and tests, but I still review every changed file before accepting the implementation.

* For repository-wide work, I reach for **Codex**. I used it for the second feature, behavior-contract work, tests, Docker, and CI because those tasks required understanding several files together rather than completing one function.

## 2. When I do not reach for AI

* I do not ask AI to make changes before I understand the requirement and know which files should be affected. Otherwise, it can produce working code that solves the wrong problem.

* I do not trust a green test result without checking what happened to the tests themselves. During the course, an AI change replaced part of my original test coverage and left me with only 36 passing tests. I used the VS Code timeline to recover the missing tests, merged 14 important cases back in, and restored the suite to 50 passing tests.

* I do not use AI as a substitute for manually opening the frontend, testing the Kanban board, creating and editing tasks, checking the API, or reading the terminal output myself.

## 3. My non-negotiables

* I will never paste `.env` contents, passwords, access tokens, API keys, private repository credentials, or real user data into an AI tool.

* AI must not silently change the application scope, remove tests, weaken validation, skip failing checks, or modify unrelated files.

* I do not commit AI-generated work until I understand what changed, inspect the Git diff, run the full test suite, and confirm that the result matches the requirement.

## 4. My review rules

* Before applying AI changes, I check the requested scope and the files it plans to modify. For this project, changes to `backend/app`, `frontend`, tests, Docker, CI, and documentation must have a clear reason.

* After applying changes, I run `git diff`, execute the full pytest suite, manually test the frontend flow, and verify important endpoints such as `/health`.

* For infrastructure changes, I require evidence beyond the code: a green GitHub Actions run, a successful Docker build, a running container, an HTTP 200 response from `/health`, and confirmation that the container runs as the non-root `app` user.

## 5. What I am still figuring out

* I am still learning when Copilot is enough and when a repository-level tool such as Codex is safer for a change that crosses multiple files.

* I am still improving how I ask AI to extend tests without rewriting or deleting the existing test suite.

* I am still deciding how much infrastructure work I should delegate to AI before I first study the Dockerfile, workflow, commands, and failure messages myself.

## Decision Card

* For a new feature I reach for: GitHub Copilot after planning the requirement with ChatGPT.
* For a code review I reach for: Codex, followed by my own Git diff and test review.
* For debugging I reach for: ChatGPT with the exact error message, command, and current folder.
* For infrastructure I reach for: Codex for the first draft, then I verify every command locally.
* I will never paste `.env` values, passwords, tokens, API keys, credentials, or private user data into an AI tool.
* My one rule is: I do not accept AI-generated work until I understand the change and verify it with tests, manual checks, and evidence.
