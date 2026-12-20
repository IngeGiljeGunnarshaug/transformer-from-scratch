# Contributing

This document defines the development conventions and contribution workflow for Transformer From Scratch.

## 1. Development Environment

The project uses Python 3.12 or newer, uv for dependencies, ruff for linting and formatting and pytest for testing.

Install the local dependencies:
```
uv sync --locked
```

Use *uv run* to execute project commands.

## 2. Issue-driven development

Every substantial change should be assosiated with a GitHub issue containg the following:

* An objective
* Requirements
* Acceptance criteria
* Limitations and scope

Keep changes within the scope of the assigned issue.

## 3. Branching strategy

The main branch must remain stable and contain verfied changes.

Create a separate branch for each issue using the following name template:
```
<type>/<issue number>-<short-description>
```

Example:

```
feature/5-contribution-workflow
```

Always use the actual assigned GitHub issue number.

Before starting development, update local main branch:

```
git switch main
git pull --ff-only
git switch -c <type>/<issue number>-<short-description>
```

Do not push changes directly to main.

## 4. Code conventions

* Follow the Ruff configurations in *pyproject.toml*
* Use descriptive function and variable names
* Prefer small functions with clearly defined responsibility
* Use type hints where appropriate
* Document non-obvious mathematical operations and tensor dimensions
* Add tests for new functionalities and bug fixes
* Avoid uneccessary dependencies and unrelated changes

## 5. Commit conventions

Each commit should contain one coherent change.

Use desrciptive commit messages following the template:
```
<type>: <short description>
```

Common commit types:

| Type | Purpose |
| --- | --- |
|feat | New functionality |
| fix | Bug fixes |
| docs | Documentation |
| test | Tests |
| refactor | Code restructuring |
| chore | Maintenance and configuraions |
| ci | Continuous integration |

Example:

```
git add CONTRIBUTING.md
git commit -m "docs: document contribution workflow"
```

## 6. Local quality checks

Before submitting a pull request, run:

```
uv sync --locked
uv run ruff check .
uv run ruff format --check .
uv run pytest
```

All checks must pass.

Formatting and automatically fixable linting violations can be fixed using:

```
uv run ruff check --fix .
uv run ruff format .
```

Review any automatically generated changes and rerun all quality checks afterward.

## 7. Pull requests

Push the feature branch:

```
git push -u origin <branch-name>
```

Create a pull request targeting main.

The pull request description must contain the following:

* A summary of the changes
* A reference to the associated issue
* Testing and verification results
* Known limitations, if applicable

Use Closes #<issue-number> when the pull request fully resolves the issue.

## 8. Continuous integration

GitHub Actions automatically runs quality workflow on pull requests targeting main and pushes to main.

The workflow verifies:

* Reproducible dependency installation
* Ruff linting
* Ruff formatting
* Pytest tests

Failing required checks must be resolved before merging. Do not bypass quality gates.

## 9. Code review

Before merging, review the complete pull request diff and verify that:

* All acceptance critera are satisfied
* The implementation is correct and maintainable
* Relevant tests are included
* All required CI checks pass
* No unrelated changes of sensitive information are included

Independent apporval is encouraged, but not currently mandatory.

## 10. Merging

Merge changes through GitHub pull requests only.

Squash merging is preferred to maintain a concise main branch history.

After merging, delete the remote feature branch and synchronize the local repository:

```
git switch main
git pull --ff-only
git branch -d <feature-branch-name>
```

If Git refuses to delete a squash-merged local branch, verify that its changes are present on main before deleting it manually.

Force pushes to main, deletion of main and merging changes with failing required checks are prohibited.

## 11. Definition of done

A cotribution is complete when:

* The issue acceptance criteria are satisfied
* Relevant documentation and tests are updated
* All local quality checks pass
* All required CI checks pass
* The PR has been reviewed and merged
* The associated issue has been closed