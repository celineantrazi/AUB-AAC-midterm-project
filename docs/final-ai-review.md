Final AI Review and Security Evidence
1. AGENTS.md guardrails

AGENTS.md exists at the repository root. It identifies the project as a FastAPI backend with a static HTML, CSS, and JavaScript frontend, explains the repository structure, and gives the commands for creating the environment, installing dependencies, running Uvicorn, running pytest, and serving the frontend. It also records coding conventions, testing expectations, commit guidance, and read-first rules requiring the documentation, existing tests, and surrounding implementation to be reviewed before changes are made.

The guardrails also state that final-project work must preserve the existing Task Tracker behavior, avoid new product features, and avoid removing or weakening tests.

2. AI code review mini-log

File reviewed: backend/app/models.py

Review comment 1

AI comment: TaskUpdate.title accepts an explicitly supplied null value even though TaskResponse.title must always be a string. A request such as {"title": null} could therefore create an inconsistent update and should be rejected in the update validator.

Grade: Useful

Reason: This comment identifies a real mismatch between the update model and response model. TaskUpdate currently returns None from its title validator, while TaskResponse requires title: str. The review is specific, points to a real file, and suggests a small correction rather than a new feature.

Review comment 2

AI comment: TaskUpdate.description permits an explicit null, but TaskResponse.description is declared as a required string. The update model should either reject null or normalize it consistently to an empty string.

Grade: Useful

Reason: The same file defines description as optional during an update but mandatory in the response. The storage layer passes supplied update values into the stored model, so this is worth testing before accepting the current behavior.

Review comment 3

AI comment: Replace the TaskStatus and TaskPriority enums with unrestricted strings so the API can accept future values without code changes.

Grade: Wrong

Reason: The fixed enum values are part of the current API contract and protect the application from unsupported statuses and priorities. Replacing them with unrestricted strings would weaken validation and change existing behavior without a requirement.

3. AI security mini-review
Security finding 1

Finding: The CORS configuration permits the "null" origin and allows all HTTP methods and headers.

File evidence: backend/app/main.py

Grade: Valid

Reason: The frontend’s known development origins are already listed explicitly, but "null" also permits requests from contexts such as locally opened files or sandboxed documents. Wildcard methods and headers broaden access beyond the methods and headers currently required by the application. This is a real low-severity concern, although allow_credentials=False reduces its impact.

Security finding 2

Finding: The Docker container runs as the root user.

File evidence: Dockerfile

Grade: False Positive

Reason: The Dockerfile creates a dedicated app user, copies the application with ownership assigned to that user, and switches to USER app before starting Uvicorn. The container is therefore intentionally configured to run without root privileges.

Security finding 3

Finding: The search parameter may allow SQL injection.

File evidence: backend/app/storage.py

Grade: Noise

Reason: The application does not construct or execute SQL queries. Tasks are stored in an in-memory Python dictionary, and search filtering is performed using normal lowercase string comparisons. SQL injection is therefore not applicable to the current implementation.

The Docker build context also excludes .env files, virtual environments, Git metadata, caches, and local editor files, which reduces the risk of accidentally copying secrets or unnecessary local data into the image.

4. Manual human check

I manually built the Docker image with:

docker build -t task-tracker:dev .

The build completed successfully with all 15 build steps finished. I also opened Docker Desktop and inspected the running tt-dev container logs. The logs showed that GET /health returned 200 OK and that GET /tasks also returned 200 OK.

This check was based on the actual Docker output and runtime logs, not simply copied from an AI response.

5. Rejected or corrected AI output

During the course, an AI-generated change replaced part of my original test suite and left the project with only 36 passing tests. A green result initially looked acceptable, but I reviewed the test files and compared them with their earlier versions in the VS Code timeline.

I recovered the missing tests and merged 14 important CRUD, validation, not-found, delete, and retrieval cases back into the suite. The corrected test suite ended with 50 passing tests. I rejected the idea that “all tests passed” was enough evidence because the AI had changed what was being tested.

This incident changed my review process: I now inspect test-file diffs as carefully as application-code diffs and do not accept a lower test count without a documented reason.

6. Rules I will carry forward
I will inspect the Git diff before accepting AI-generated code, especially when tests or configuration files are changed.
I will not treat a green test result as sufficient until I confirm that existing tests were not removed, weakened, or skipped.
I will verify infrastructure work with real commands and runtime evidence, including CI results, Docker builds, endpoint responses, and container-user checks.
7. Ownership statement

I am comfortable submitting this repository as my own work because I understand the application structure, API behavior, tests, CI workflow, and Docker configuration. AI helped me plan, implement, review, and document parts of the project, but I inspected its changes and corrected output that did not preserve the required behavior. I personally ran the tests, checked the frontend and API behavior, built the Docker image, and reviewed the runtime evidence. The final decisions about what to accept, reject, or correct were mine.

# Personal AI Usage Rules

| Rule category | Draft rule | Evidence from my notes | What is still vague? | Revised rule |
|---|---|---|---|---|
| What I will never paste | I will never paste sensitive or unauthorized material into an AI tool. | The worksheet identifies live tokens, API keys, database credentials, production configuration, real user information, and unauthorized employer code as High risk. It also calls for sanitizing private repositories, schemas, logs, and package manifests. | "Sensitive material" does not identify exactly what must be blocked or sanitized. | I will never paste live tokens, API keys, database credentials, production configuration, real users' names, emails or task content, or employer-private code without confirmed authorization. For private project material, I will share only the smallest relevant excerpt after replacing secrets and identifying information with placeholders or synthetic data. |
| What I will always verify before accepting | Missing - add course evidence | The worksheet discusses what information was shared, but it does not document how AI-generated output was checked before acceptance. | What must be checked, how it must be checked, and what counts as successful verification are all missing. | Missing - add course evidence |
| How I will record AI contributions | Missing - add course evidence | The worksheet does not contain notes about documenting prompts, generated code, edits, commits, or other AI contributions. | Where contributions should be recorded and what details each record must contain are missing. | Missing - add course evidence |
