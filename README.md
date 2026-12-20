# Coffee Machine

Author: Desiree Payoyo

Hello, this is my repository for the DevOps Continuous Assessment. For this project, I built a simple project called Coffee Maker to demonstrate core DevOps workflows such as Agile project tracking, issue management with DoR/DoD, git branching strategies, and unit testing.

## What's in here?
* **`src/coffee_maker.py`:** The CoffeeMaker class. It tracks water, beans and milk, brews espresso and latte, and only uses resources if there's enough for the drink.
* **`tests/test_coffee_maker.py`:** The test suite, built with `pytest`. It tests the default levels, adding resources, brewing espresso and latte, not having enough water, rejecting bad input, and that a failed brew logs a warning.
* **`pytest.ini`:** pytest settings so all tests run with one command.
* **`requirements.txt`:** What the project needs to run the tests (pytest).
* **`SECURITY.md`:** How to report a security problem.
* **`.github/workflows/`:** The GitHub Actions workflows (`ci-pipeline.yml`, `single-test.yml` and the class demo).
* **`.github/dependabot.yml`:** Dependabot settings to keep the dependencies up to date.

## Git Branching Strategy
To keep things organised and simulate a real development environment, I'm using a **Feature Branch Workflow**:
* `main`: This is the main branch. I don't push directly here, it's reserved for stable code. The only exception was the initial repository setup (README.md and LICENCE.md).
* **One branch per task**, named `<type>/<issue-number>-<short-description>`. The type shows what kind of work it is:
  * `feature/` - new features, e.g. `feature/20-security`
  * `test/` - new tests, e.g. `test/10-latte-brewing`
  * `ci/` - GitHub Actions, e.g. `ci/19-single-test`
  * `chore/` - setup and tidying, e.g. `chore/8-pytest-config`
  * `fix/` - fixing mistakes, e.g. `fix/remove-duplicate-test`
  * `docs/` - documentation, e.g. `docs/13-readme-fixes`
* **Pull Requests:** Changes are merged back into `main` using Pull Requests that link directly to their respective issues on the GitHub Board to have full traceability.
* **Branches are kept** after merging, so the full history of the project can be seen.

## How to Run the Tests
Make sure you have Python installed, then run these from the project folder (the first command installs pytest):

```bash
python -m pip install -r requirements.txt
python -m pytest
```

To run just one test:

```bash
python -m pytest tests/test_coffee_maker.py::test_brew_latte
```

## CoffeeMaker Class
A simple class that tracks:
* water level (ml)
* beans level (g)
* milk level (ml)

Methods:
* `add_resources(water, beans, milk)` - adds resources to the machine. Rejects negative numbers or text with a `ValueError`.
* `brew_espresso()` - uses 50ml water and 10g beans
* `brew_latte()` - uses 200ml water, 20g beans and 150ml milk

If there isn't enough for a drink, nothing is used up and the machine logs a warning instead.

## GitHub Actions (CI/CD)
I have three workflows in `.github/workflows/`:

* **`ci-pipeline.yml`** - my main pipeline. It runs the **full test suite** automatically.
* **`single-test.yml`** - runs **one specific test** (`test_brew_latte`) on every pull request into `main`. It can also be run manually with the "Run workflow" button.
* **`github-actions-demo.yml`** - the Quick Start demo from class.

### The pipeline stages
`ci-pipeline.yml` has four jobs that run in order: **build → test → package → deploy**.

| Job | What it does |
|---|---|
| **build** | Installs `requirements.txt` and runs `python -m compileall src` to check the code has no syntax errors |
| **test** | Runs the full test suite with `python -m pytest -v` |
| **package** | Zips the code, requirements and README into `coffee-maker.zip` and uploads it as an artifact |
| **deploy** | Downloads that zip, unzips it and checks the CoffeeMaker class loads from it |

There's no real server for this project, so the deploy job stands in for a deployment by checking the packaged code actually works.

### Why the jobs are separate
I split the pipeline into separate jobs instead of one command that does everything because:
* **If something fails, I can see exactly which stage broke** (build, test, package or deploy) in the Actions tab.
* **Each job uses `needs:`**, so it only runs if the one before it passed. Broken code never gets packaged or deployed.
* **Each job can have its own rules** for when it runs (see below).

### Which jobs run when
| What happens | build | test | package | deploy |
|---|---|---|---|---|
| Push to a work branch (e.g. `feature/…`, `ci/…`) | ✅ | ✅ | skipped | skipped |
| Pull request into `main` | ✅ | ✅ | ✅ | skipped |
| Merge into `main` (push to `main`) | ✅ | ✅ | ✅ | ✅ |

* Work branches only build and test, so I get quick feedback while working.
* **package** only runs on `main` or a pull request into `main`, so I can check the package gets made before merging.
* **deploy** only runs on a push to `main`, so nothing is deployed until a pull request has been merged.

## Logging
`coffee_maker.py` uses Python's `logging` module instead of `print`:
* **INFO** when a drink is brewed successfully
* **WARNING** when there aren't enough resources for a drink

Logs are saved to `coffee_maker.log` with the time and level on each line. Log files are in `.gitignore`, so they're never committed.

I kept the logging small on purpose: it only logs useful events, not every change, so there's less to store and look through. It also doesn't log any personal information, since logs can be a security risk if someone gets access to them.

## Security
* **`SECURITY.md`** explains how to report a problem privately.
* **Dependabot** checks pytest and my GitHub Actions weekly, and alerts and security updates are turned on in Settings.
* **Secret files** (`.env`, keys) are in `.gitignore`, and Secret Protection with push protection is turned on.
* **`main` is protected** with a branch ruleset, so every change has to go through a pull request.
* **Input validation:** `add_resources()` rejects negative numbers and text, and there's a unit test for it.

## AI Usage
I used an AI assistant (ChatGPT) while working on this project.
* Explaining Git, pull requests, GitHub Actions, YAML, CI/CD, pytest, Dependabot and logging in simple words
* Explaining what each part of my workflow files and the Actions logs means
* Help planning the work into small steps, branches and commita
* Help writing the ci-pipeline.yml workflow, including the if: rules for package and deploy
* Help with the code for the input validation, logging and the new tests
* Help with the structure of SECURITY.md and dependabot.yml
* Help understanding and fixing errors, like pytest not being recognised, Vim, OneDrive blocking Git and the Node.js 20 warning
* Help writing the README sections


## Licence
See [LICENCE.md](LICENCE.md).