# Python Calculator

A command-line calculator built to practise Git and GitHub workflows.

> **Note:** I completed this project alone. I simulated three developer
> roles using separate local clones and branches to practise a team workflow.

## Features

- **Basic:** add, subtract, multiply, divide
- **Advanced:** power, square root, percentage, modulus
- **Scientific:** sine, cosine, tangent, logarithms, factorial
- **History:** shows successful calculations from the current session

## How to Run

```bash
git clone https://github.com/HemanthGHub/python-calculator.git
cd python-calculator
python calculator.py
```

## Run Tests

```bash
python -m unittest -v
```

## Simulated Roles

| Clone           | Work                                   | Branches                                               |
| --------------- | -------------------------------------- | ------------------------------------------------------ |
| dev1-lead       | Basic operations, tests, documentation | `feature/basic-ops`, `feature/tests-ci`, `docs/readme` |
| dev2-advanced   | Advanced operations                    | `feature/advanced-ops`                                 |
| dev3-scientific | Scientific functions, history          | `feature/scientific`, `feature/history`                |

## Git and GitHub Practices

- Feature branches and pull requests
- Resolved a merge conflict in `calculator.py`, caused by two branches
  changing the same lines
- Used an Issue to plan the history feature
- Ran tests automatically with GitHub Actions
- Protected the `main` branch
- Used `.gitignore` for Python cache files
