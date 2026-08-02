# Governance Worksheet

## What I Shared

| Item shared | Risk | Reason | Safer future version | Ambiguity to resolve |
|---|---|---|---|---|
| A React component from a public course task-tracker project | Low | It is public toy-project code with no sensitive data or proprietary logic. | Paste only the component and remove unrelated project metadata. | None |
| A debugging prompt containing a fabricated task such as "Finish Module 5 homework" | Low | The content is fictional course data and contains no sensitive information. | Continue using clearly fictional tasks and placeholder names. | None |
| A complete private repository without secrets or personal data | Medium | The repository contains non-public code and implementation details even though it has no secrets or PII. | Share only the smallest relevant function or create a minimal reproducible example. | None |
| An internal database schema containing only fictional task records | Medium | The schema reveals non-public implementation and system-design details. | Replace table and field names with generic equivalents and include only the relevant relationships. | None |
| A `.env` file containing a working API key | High | A working credential could allow unauthorized access or charges. | Replace every secret with placeholders such as `API_KEY=REDACTED` and describe only its expected format. | None |
| A GitHub personal access token pasted into a terminal transcript | High | The token is an active credential that may grant repository or account access. | Remove the token entirely and use a fake value such as `ghp_EXAMPLE_REVOKED_TOKEN`. | None |
| A production configuration file containing database credentials | High | It exposes secrets and information about a production environment. | Provide a sanitized configuration with fake hostnames, usernames, passwords, and identifiers. | None |
| An error log containing real users' names, email addresses, and task descriptions | High | The log contains real personal data and potentially confidential user content. | Replace identities with synthetic values and remove or generalize task descriptions. | None |
| A screenshot of the application dashboard | Undetermined | A screenshot could be Low if it contains only fabricated course data, but High if it displays real user or credential information. | Crop it to the relevant interface element and replace all displayed data with synthetic examples. | Whether the screenshot contained real names, emails, tokens, private URLs, or other sensitive data. |
| Code copied from an employer's private repository | High | The code may be proprietary and might have been shared without authorization. | Recreate the technical problem using original, generic pseudocode after confirming organizational policy. | None |
| A package manifest listing dependencies from a private course repository | Medium | It reveals non-public technical context but normally contains no secret unless credentials or private registry tokens are embedded. | Share only the relevant dependency names and versions, removing registry URLs and authentication settings. | None |
| A publicly documented API error with a fake request payload | Low | Public technical information combined with synthetic data does not expose sensitive material. | Keep using fabricated payloads and omit unnecessary headers or identifiers. | None |

## Habit-Change Priorities

Priority is based on potential harm and how quickly the habit should change.

| Priority | Item shared | Risk | Habit to change first |
|---:|---|---|---|
| 1 | GitHub personal access token in a terminal transcript | High | Never paste live tokens; redact them and immediately revoke any token accidentally shared. |
| 2 | Production configuration containing database credentials | High | Keep production configuration out of prompts and create sanitized example configs. |
| 3 | `.env` file containing a working API key | High | Review copied files for secrets and replace every value with an obvious placeholder. |
| 4 | Error log containing real users' names, emails, and tasks | High | Sanitize logs automatically before sharing them with any AI tool. |
| 5 | Code from an employer's private repository | High | Confirm authorization and organizational policy before sharing workplace code. |
| 6 | Complete private repository without secrets or PII | Medium | Share only the smallest code excerpt needed to reproduce the issue. |
| 7 | Internal database schema with fictional records | Medium | Generalize private schema names and include only relevant relationships. |
| 8 | Package manifest from a private repository | Medium | Share only relevant dependencies after removing private registry and repository details. |


