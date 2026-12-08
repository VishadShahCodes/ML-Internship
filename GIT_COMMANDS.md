# Git Commands

My notes on the Git commands I use in this repository.

## Setup (one time)

| Command | What it does |
|---|---|
| `git config --global user.name "Your Name"` | Set the name shown on commits |
| `git config --global user.email "you@example.com"` | Set the email shown on commits |
| `git clone <repo-url>` | Download a repository from GitHub |

## Daily Workflow

| Command | What it does |
|---|---|
| `git status` | Show which files are changed, staged or new |
| `git add <file>` | Stage one file |
| `git add .` | Stage all changes |
| `git commit -m "message"` | Save the staged changes as a commit |
| `git push` | Upload commits to GitHub |
| `git log --oneline` | Show the commit history, one line each |
| `git diff` | Show changes that are not staged yet |

```
edit files -> git add . -> git commit -m "message" -> git push
```

## Branches

A branch is a separate line of work. Changes on one branch do not affect the others.

| Command | What it does |
|---|---|
| `git branch` | List local branches (`*` marks the current one) |
| `git branch -a` | List local and GitHub branches |
| `git branch <name>` | Create a branch without switching to it |
| `git switch <name>` | Move to an existing branch |
| `git switch -c <name>` | Create a new branch and move to it |
| `git push -u origin <name>` | Upload a new branch to GitHub (first push only) |
| `git merge <name>` | Bring the changes of `<name>` into the current branch |
| `git branch -d <name>` | Delete a local branch that is already merged |
| `git push origin --delete <name>` | Delete a branch on GitHub |

Example:

```
git switch -c feature/data-cleaning
git add .
git commit -m "Add data cleaning script"
git push -u origin feature/data-cleaning
```

## Pull

`git pull` downloads new commits from GitHub and adds them to the current branch.

| Command | What it does |
|---|---|
| `git pull` | Get the latest changes for the current branch |
| `git pull origin main` | Get the latest changes from `main` into the current branch |
| `git fetch` | Download changes from GitHub without changing my files |

Always pull before starting work, so my branch is up to date.

## Stash

`git stash` saves unfinished changes for later and gives a clean working folder.
Useful when I need to switch branches but am not ready to commit.

| Command | What it does |
|---|---|
| `git stash` | Save changes and clean the working folder |
| `git stash -m "message"` | Save changes with a name |
| `git stash list` | Show all saved stashes |
| `git stash pop` | Bring back the latest stash and remove it from the list |
| `git stash apply` | Bring back the latest stash and keep it in the list |
| `git stash drop` | Delete the latest stash |

Example:

```
git stash
git switch main
git pull
git switch python
git stash pop
```

## Undo

| Command | What it does |
|---|---|
| `git restore <file>` | Throw away changes in a file (back to the last commit) |
| `git restore --staged <file>` | Unstage a file but keep the changes |
| `git rm <file>` | Delete a file and stage the deletion |

## Branch Naming

- Use lowercase letters and hyphens, no spaces: `data-cleaning`, not `Data Cleaning`
- Start with the type of work, then a short description:

| Prefix | Used for | Example |
|---|---|---|
| `feature/` | New work | `feature/linear-regression` |
| `fix/` | Fixing a bug | `fix/csv-loading-error` |
| `docs/` | Notes and README changes | `docs/git-commands` |
| `experiment/` | Trying something out | `experiment/random-forest` |

- Keep it short and clear about what the branch is for

## Commit Messages

- Start with a verb in the present tense: Add, Fix, Update, Remove
- Keep the first line short (about 50 characters)
- Say what changed, not "updated files"
- One commit for one change

| Good | Bad |
|---|---|
| `Add Day 1 Python basics programs` | `changes` |
| `Fix division by zero in calculator` | `fixed stuff` |
| `Update README with Day 2 log` | `final final v2` |
| `Remove unused test file` | `asdf` |

## Branches in This Repository

| Branch | Used for |
|---|---|
| `main` | README and overview |
| `python` | Python practice programs |
| `machine-learning` | Machine learning work |
