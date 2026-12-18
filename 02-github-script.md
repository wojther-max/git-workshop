# Part 2: GitHub and a simple SDLC workflow (instructor script)

**Duration:** ~45 min · **Starts from:** `~/my-calculator` at checkpoint 8 (`./reset-demo.sh 8`)
**Story:** the calculator goes to GitHub, then one feature (a √ button in the free place on the keypad) goes through the whole team workflow:
**issue → branch → tests → pull request → CI → review → merge → release.**

**Tools:** everything on GitHub is done **in the browser**, the way students will do it. On the laptop we only use plain `git`.
(`gh` is used only to prepare and rehearse, never in front of students.)

## Learning goals
After this part, a student can:
1. Create a repo on github.com, push a local repo to it, and pull changes back
2. Describe the flow issue → branch → pull request → review → merge
3. Explain what CI is, and read a red or green check on a pull request
4. Explain why `main` is protected, and link a PR to an issue with `Closes #N`

**Out of scope:** forks, rebase or squash strategies, deployments, GitHub Projects boards (mention as "next steps").

---

## Before class (instructor)

```bash
./reset-demo.sh 8          # ~/my-calculator with README, tests and CI already committed
cd ~/my-calculator && git lg
python -m venv .venv && source .venv/bin/activate && pip install pytest   # as the README says
pytest                           # 6 passed. Keep this terminal (venv active) for the whole demo
git config --global user.name    # must be set! otherwise commits aren't linked to your GitHub account
ssh -T git@github.com            # "Hi <name>! You've successfully authenticated"
```
- On github.com, make sure **no repo called `my-calculator` exists** (rename or delete the rehearsal one)
- Browser zoom at 150% or more, logged in, with your profile page open
- Keep the rehearsal repo's screenshots or tabs ready as a fallback

**Explain at the start:** "Before class I added three things: a README, tests in `test_calc.py`, and a CI workflow in `.github/workflows/ci.yml`. Let's look at them briefly." Show `test_calc.py` (plain `assert`s) and run `pytest` locally (all green).

---

## 1. Why GitHub (3 min, slides)

- **git** is the tool on your laptop. **GitHub** is a website that keeps a copy of the repo, so people can work on it together.
- **Remote** = another copy of the repo (on GitHub, called `origin`)
- `push` sends your commits up, `pull` brings others' commits down, `clone` copies a repo to your laptop

## 2. Create the repo and push (5 min)

**In the browser:** `+` (top right) → **New repository**
- Name: `my-calculator`, **Public**
- **Do not** add a README, .gitignore or license (we already have them; adding them causes a conflict)
- **Create repository**

GitHub shows a page "…or push an existing repository from the command line". Click **SSH**, then copy the commands:
```bash
git remote add origin git@github.com:<you>/my-calculator.git
git push -u origin main
git remote -v              # origin → github.com/<you>/my-calculator
```
Refresh the page and give a tour:
- **Code**: the files, the rendered README
- **Commits** (the clock icon): the same history as `git lg`, including the conflict merge from Part 1
- **Actions**: the CI already ran on the push. It's green ✓. Click into it and show the `pytest -v` output.

**Say:** "Every push runs our tests on a clean computer in the cloud. That's CI, continuous integration."

### Follow-along #3 (5 min)
Students push **their own** `my-calculator` from Part 1 the same way: New repository (empty) → SSH → `git remote add` → `git push -u origin main`.
The usual problems:
- `Permission denied (publickey)`: the SSH key isn't added (the setup homework), so use the HTTPS URL instead and log in when asked
- `remote origin already exists`: `git remote remove origin` and try again
- They added a README on GitHub: `git pull --no-rebase origin main --allow-unrelated-histories`, then push

## 3. The team flow (3 min, slide)

Show the flow diagram: **Issue → Branch → Pull request → CI ✓ → Review → Merge → Release.**
**Say:** "In a team, nobody pushes straight to `main`. Every change is planned, reviewed and tested. Let's set the rules."

## 4. Protect `main` (5 min)

**In the browser:** repo **Settings → Rules → Rulesets → New ruleset → New branch ruleset**
- Ruleset name: `Protect main`
- Enforcement status: **Active**
- Target branches: **Add target → Include default branch**
- Rules (leave "Restrict deletions" and "Block force pushes" ticked):
  - ✓ **Require a pull request before merging** (required approvals: 0)
  - ✓ **Require status checks to pass** → **Add checks** → type `test` → pick it
- **Create**

**Say:** "Two rules: changes only through a pull request, and the tests must pass."

**Prove it, live:**
```bash
git commit --allow-empty -m "Try to skip the review"
git push                   # REJECTED: "Changes must be made through a pull request"
                           #           "Required status check "test" is expected"
git reset --hard origin/main   # (instructor only) throw away my local attempt
```
**Say:** "Even I, the owner, can't push to main now. That's the point."

Backup if the clicking goes wrong: `~/Work/git-workshop/protect-main.sh <you>/my-calculator` creates the same ruleset.

## 5. Plan: an issue (4 min)

"Users keep asking for a square root. And look, there's a free place on the keypad for it."
**In the browser:** **Issues → New issue**
- Title: `Add a square root (√) button`
- Description: `Users want to calculate √x of the number on the display. Use the free place next to C. A negative number should show Error, not crash.`
- **Create**

It gets number **#1**. (The pull request you open later will be **#2**: issues and PRs share one numbering.)

**Interactive moment (2 min):** students open your repo (paste the URL in the chat) and create an issue with **their own idea** for the calculator ("Add %", "Add keyboard support", "Add a ± button" …). Show the list filling up.

## 6. Branch and tests first (6 min)

```bash
git switch -c feature/1-sqrt          # the issue number in the name links it in people's heads
cp ~/Work/git-workshop/snapshots/test_calc-v2.py test_calc.py
git diff                              # two new tests: sqrt(9) == 3, and sqrt(-1) must fail
pytest                                # 2 FAILED: the tests describe what we want
git commit -am "Add tests for square root"
git push -u origin feature/1-sqrt     # -u: remember where this branch goes
```
**In the browser:** a yellow banner appears: **"feature/1-sqrt had recent pushes" → Compare & pull request**
- Title: `Add square root button`
- Description: `Closes #1`
- **Create pull request**

On the pull request page:
- It's PR **#2**, and **Closes #1** links it to the issue (see the issue's sidebar)
- **CI runs**, and after ~30 s goes **red ✗**. Click **Details** to show which test failed: `calc has no attribute 'sqrt'`
- The **Merge** button is blocked: "Required status check 'test' failed"

**Say:** "CI caught it before it reached main. Red is good news here: it's cheap to fix now."

## 7. Implement and turn CI green (5 min)

```bash
cp ~/Work/git-workshop/snapshots/calc-v3.py calc.py
cp ~/Work/git-workshop/snapshots/app-v4.py app.py
git diff                   # calc.sqrt(), "√" in the free place, and what pressing it does
python app.py              # 16 √ shows 4; 2 − 5 = then √ shows Error
pytest                     # all green
git commit -am "Add square root button"
git push                   # no -u needed now
```
Back in the PR (refresh): the new commit appears, CI runs again and turns **green ✓**. The merge button unlocks.

## 8. Review (5 min)

Open the **Files changed** tab: this is what a reviewer sees, the same red/green diff as `git diff`.

**Interactive moment:** students open the PR and comment on a line (hover the line, click the blue **+**). Example prompts: "What happens with √ of a negative number?", "Should results be rounded?"
Answer one comment live, then **Resolve conversation**.

**Say:** "Review is about the code, not the person. Ask questions, suggest, explain why."

(In a real team, the ruleset would also require 1 approval. We left it at 0 because you can't approve your own PR.)

## 9. Merge, then update locally (4 min)

**In the browser:** **Merge pull request → Confirm merge**, then **Delete branch**.
- Open **Issues**: #1 is **closed automatically** by "Closes #1"
- **Actions**: CI runs again on `main`

```bash
git switch main
git pull                   # brings the merge commit down
git lg                     # feature/1-sqrt joined main
git branch -d feature/1-sqrt
python app.py              # √ is there on main
```

## 10. Release (3 min)

**In the browser:** on the repo page, right sidebar **Releases → Create a new release** (or **Draft a new release**)
- **Choose a tag** → type `v1.1.0` → **Create new tag: v1.1.0 on publish**
- Title: `Square root`
- **Generate release notes** (lists the merged PR automatically)
- **Publish release**

**Say:** "A tag marks a version. Anyone can now download exactly v1.1.0."

## 11. Recap (3 min)

| Step | Where | How |
|---|---|---|
| Plan | GitHub: Issues | New issue (#1) |
| Develop | Laptop | `git switch -c feature/1-sqrt`, commits |
| Share | Laptop → GitHub | `git push -u origin feature/1-sqrt` |
| Propose | GitHub: Pull requests | Compare & pull request, description `Closes #1` |
| Test | GitHub: Actions (CI) | runs `pytest` on every push |
| Review | GitHub: PR → Files changed | comments, suggestions, approval |
| Merge | GitHub: PR | Merge button (only when CI is green) |
| Update | Laptop | `git switch main`, `git pull` |
| Release | GitHub: Releases | Draft a new release, tag `v1.1.0` |

**Next steps for students:** pick one of the issues created today and implement it in your own repo with the same flow.

---

## Recovery

| Problem | Fix |
|---|---|
| Local repo is in a mess | `./reset-demo.sh 8`, then `git remote add origin git@github.com:<you>/my-calculator.git && git push -u --force origin main` (only possible **before** the ruleset exists) |
| CI is slow or GitHub is down | Show the rehearsal repo, keep going locally with `pytest` |
| "Repository name already exists" | The rehearsal repo is still there: rename it in its Settings, or use `my-calculator-live` |
| Push rejected on the feature branch | You're on `main`: `git switch feature/1-sqrt` |
| CI didn't start on the PR | Check the Actions tab, and that `.github/workflows/ci.yml` is on `main` |
| `test` doesn't appear under "Add checks" | CI must have run at least once: check the Actions tab, then try again |

## After the rehearsal
Delete the rehearsal repo: **Settings → General → Danger zone → Delete this repository**.
