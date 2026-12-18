# Part 1: Git basics (instructor script)

**Duration:** ~35 min · **Audience:** beginning Python programmers, own laptops with git + GitHub account
**Demo project:** `my-calculator`, a small tkinter calculator (`calc.py` = the maths, `app.py` = the window).
It grows through this part, and in Part 2 it goes to GitHub and gets a √ button through a full pull request flow.

## Learning goals
After this part, a student can:
1. Explain why version control is useful and what a commit is
2. Use the basic loop `status` → `add` → `commit` and name the 3 areas
3. Read history and changes with `log`, `diff`, `show`
4. Undo common mistakes (`restore`, `restore --staged`) and use `.gitignore`
5. Create and merge a branch, and resolve a simple conflict

**Out of scope** (mention in one sentence at most): rebase, reset, stash, cherry-pick, internals.

---

## Before class (instructor)

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
git config --global init.defaultBranch main
git config --global core.editor "code --wait"     # or nano: avoid getting stuck in vim live
git config --global alias.lg "log --oneline --graph --all --decorate"
export LANG=en_US.UTF-8                            # English git messages in the demo terminal
python -m tkinter                                  # a small test window must open (Arch: pacman -S tk)
```
- Use a big terminal font (≥ 20pt), with VS Code and the terminal side by side, and the calculator window visible
- `./reset-demo.sh <checkpoint>` rebuilds `~/my-calculator` at any point (see the bottom of this file)
- `snapshots/` has every version of the code, so copy from there instead of typing long blocks live
- **Rehearse the conflict (section 6) once.**

## Student setup (send 2 days before)
```bash
git --version                     # need 2.23+ (for `git switch`)
python --version                  # 3.10+
python -m tkinter                 # a small window must open
                                  #   Linux: sudo apt install python3-tk / sudo pacman -S tk
git config --global user.name "Your Name"
git config --global user.email "same-email-as-your-github-account"
git config --global init.defaultBranch main
git config --global core.editor "code --wait"     # or "nano"
```
**SSH key for GitHub** (needed in Part 2, takes 5 min, often fails on the day, so do it as homework):
```bash
ssh-keygen -t ed25519 -C "your-github-email"    # press Enter for every question
cat ~/.ssh/id_ed25519.pub                       # copy the whole line
```
Then on github.com: **Settings → SSH and GPG keys → New SSH key**, paste, save. Check with `ssh -T git@github.com` ("Hi <name>! You've successfully authenticated").

Share the `starter/` folder (`calc.py`, `app.py`) with students before class.

---

## 1. Why git (5 min, slides)

**Say:** "Who has a folder with `project_final`, `project_final2`, `project_final_REALLY`? Git fixes that."

- A **commit** is a *save point*: a snapshot of your files, plus a message, author and time
- You can go back, compare, experiment safely, and work with others without emailing zips
- **The 3 areas** (keep this diagram visible for the whole part):

```
 Working directory  --git add-->  Staging area  --git commit-->  Repository
 (your files)                     ("waiting room")              (history of save points)
```

**Say:** "You choose *what* goes into the next save point. That's what staging is for."

## 2. First commit (5 min) · checkpoint 0 → 2

```bash
mkdir ~/my-calculator && cd ~/my-calculator
git init
ls -a                      # point at .git: "this hidden folder IS the repository"
git status                 # "No commits yet". Get used to running status!
cp ~/Work/git-workshop/starter/*.py .   # calc.py + app.py
python app.py              # show the window: 6 + 3 = 9, 1 ÷ 3, C
```
Briefly show the two files: `calc.py` is plain functions (`add`, `subtract`, …), and `app.py` builds the keypad and calls them.
Point at the two **empty places** in the top row: "We'll fill those with new buttons later today." 
```bash
git status                 # untracked (red): git sees them but doesn't track them
git add calc.py app.py
git status                 # staged (green): point at the diagram, they're in the waiting room
git commit -m "Add basic calculator"
git log
```
**Say:** "That long hex string is the commit's ID. The message is for *future you*."

### Follow-along #1 (3 min)
Students do the same on their laptops with the starter files: `mkdir`, `init`, copy, `python app.py`, `add`, `commit`, `log`.
Walk around. The usual problems are a missing `user.name` or `user.email`, a commit without `-m` that opens an editor, or tkinter missing on Linux.

## 3. Changes and history (5 min) · → checkpoint 3

**Find a bug live:** press `5 ÷ 0 =`. Nothing happens in the window, and the terminal shows a `ZeroDivisionError` traceback.
Fix it: copy `snapshots/app-v2.py` over `app.py`. It wraps the calculation in `try`/`except` and shows `Error`, like a real calculator.
```bash
git status                 # modified
git diff                   # red = removed, green = added (before staging)
git add app.py
git diff                   # empty! the changes are in staging now
git diff --staged          # ...there they are
git commit -m "Show Error when dividing by zero"
git lg                     # short history
git show HEAD~1            # look at any earlier save point
```
**Good vs bad commit message:** show `fix stuff` next to `Show Error when dividing by zero`.
Rule of thumb: finish the sentence *"This commit will…"*.

## 4. "Oops" moments (5 min) · → checkpoint 4

**Discard a bad edit:**
```bash
# delete the divide function in calc.py and save
python app.py              # won't even start: AttributeError, calc has no divide
git restore calc.py        # back to the last commit
python app.py              # fine again
```
**Unstage something:**
```bash
echo "# TODO: more buttons" >> calc.py && git add calc.py
git restore --staged calc.py    # out of the waiting room, the edit stays in the file
git restore calc.py             # and discard it
```
**Keep junk and secrets out with `.gitignore`:**
```bash
git status                 # __pycache__/ appeared: Python made it when app.py imported calc
echo "API_KEY=super-secret-123" > .env   # "imagine a key for a currency-rates API"
git status                 # git wants to track both: danger!
printf '.env\n__pycache__/\n' > .gitignore
git status                 # both gone, .gitignore shows instead
git add .gitignore
git commit -m "Ignore secrets and Python cache"
```
**Say:** "Once a secret is pushed to GitHub, consider it leaked. Ignore it *before* the first commit."

## 5. Branches (5 min) · → checkpoint 5

**Say:** "A branch is a parallel line of work. Experiment there, and main stays safe."

```bash
git switch -c feature/power
```
Add to `calc.py`:
```python
def power(a, b):
    return a ** b
```
…and in `app.py`: add `"xʸ": calc.power,` to `OPERATIONS`, and put `"xʸ"` in the free place in `LAYOUT`'s top row (or copy `snapshots/calc-v2.py` and `snapshots/app-v3.py`).
```bash
python app.py              # new xʸ button: 2 xʸ 10 = 1024
git commit -am "Add power operation"   # -a = add all tracked files
git switch main            # WOW moment: the code disappears in the editor
python app.py              # ...and the button is gone
git switch feature/power   # it's back
git switch main
git merge feature/power    # fast-forward: main simply moves forward
git lg
```

## 6. Merge conflict, live (6 min) · → checkpoint 6 → 7

**Say:** "What if two people change the *same line*?"

```bash
git switch -c feature/title
# in app.py:  root.title("Calculator")  →  root.title("Workshop Calculator")
git commit -am "Name the window after the workshop"

git switch main
# in app.py:  root.title("Calculator")  →  root.title("Calculator 1.0")
git commit -am "Show the version in the title"

git lg                     # two lines of work have split apart
git merge feature/title    # CONFLICT
git status                 # "both modified"
```
Open `app.py`:
```
<<<<<<< HEAD
root.title("Calculator 1.0")
=======
root.title("Workshop Calculator")
>>>>>>> feature/title
```
**Say:** "Top = what's on my branch (HEAD). Bottom = what's coming in. Git doesn't know which one is right. *You* decide."

Resolve to `root.title("Workshop Calculator 1.0")`, delete the markers, then:
```bash
python app.py              # always check that it still runs! (look at the window title)
git add app.py
git commit                 # editor opens with a ready message: save and close
git lg                     # the graph shows the two lines joining
```
**Key message:** "A conflict is not an error. Git is asking you a question."

### Follow-along #2 (optional, if time allows)
Students create a branch, change one line, commit, switch to `main`, merge.

## 7. Recap (2 min)

| Command | Meaning |
|---|---|
| `git status` | Where am I, what changed? **Run it constantly** |
| `git add <file>` | Put a change into the waiting room |
| `git commit -m "..."` | Create a save point |
| `git log --oneline` / `git diff` | History / what changed |
| `git restore <file>` | Throw away uncommitted changes |
| `git switch -c <name>` | New branch |
| `git merge <branch>` | Bring a branch's work into the current one |

**Bridge to Part 2:** "All of this lives only on my laptop. Next: put it on GitHub and work as a team."

---

## Recovery: `reset-demo.sh`

```bash
./reset-demo.sh 6          # rebuild ~/my-calculator at checkpoint 6, then: cd ~/my-calculator
./reset-demo.sh 4 /some/dir
```
| Checkpoint | State |
|---|---|
| 0 | empty folder (start of section 2) |
| 2 | first commit: basic calculator |
| 3 | "Error on ÷ 0" commit |
| 4 | `.gitignore` committed, `.env` ignored |
| 5 | `feature/power` merged |
| 6 | conflict ready: run `git merge feature/title` |
| 7 | conflict resolved |
| 8 | Part 2 start: README, tests and CI added |
| 9 | Part 2 end: √ feature merged (reference only) |

The script only deletes folders it created itself, and it turns off `rerere` in the demo repo so a rehearsal never pre-resolves the live conflict.

## Pitfalls to watch for
- **Stuck in vim** after `git commit` without `-m`: type `:wq` + Enter (or set `core.editor` beforehand)
- **`git switch` with uncommitted changes** is refused, or carries the changes across. Commit first.
- **Running commands outside the repo**: `fatal: not a git repository`, so `cd ~/my-calculator`
- **The window doesn't update after `git switch`**: close it and run `python app.py` again
- **Windows line endings** warnings (`LF will be replaced by CRLF`) are harmless, so tell them up front
