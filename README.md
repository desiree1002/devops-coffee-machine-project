# Coffee Machine 

Author: Desiree Payoyo

Hello, this is my repository for the DevOps Continuous Assessment. For this project, I built a simple project called Coffee Maker to demonstrate core DevOps workflows such as Agile project tracking, issue management with DoR/DoD, git branching strategies, and unit testing.

## What's in here?
* **`src/coffee_maker.py`:** The CoffeeMaker class. It tracks water, beans and milk, brews espresso and latte, and only uses resources if there's enough for the drink.
* **`tests/test_coffee_maker.py`:** The test suite, built with `pytest`. It tests the default levels, adding resources, brewing espresso and latte, not having enough water, and rejecting bad input.
* **`pytest.ini`:** pytest settings so all tests run with one command.
* **`requirements.txt`:** What the project needs to run the tests (pytest).
* **`SECURITY.md`:** How to report a security problem.
* **`.github/`:** The GitHub Actions workflows and the Dependabot settings.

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
Make sure you have Python and `pytest` installed, then run the tests from the project folder:

```bash
python -m pip install -r requirements.txt
python -m pytest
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

If there isn't enough for a drink, nothing is used up and the machine shows a message instead.

## Licence
See [LICENCE.md](LICENCE.md).