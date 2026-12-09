# Roommate Bill Splitter

A web app that splits a household's shared monthly bills evenly between roommates, then checks whether each person can actually afford their share once their own personal bills are counted.

**NJIT · CS 100 · Fall 2026 · Group Project**
Built with HTML, CSS, JavaScript, and Python (Flask).

## Why We Built It

Roommates usually split bills evenly, but they rarely earn the same amount, and they don't all have the same personal bills. An equal share can be easy for one person and too much for another. This app makes that difference easy to see.

## Features

- Add or remove roommates, each with a monthly income and their own personal bills (car loan, student loan, phone, and so on)
- Enter the shared bills: rent, utilities, internet, and cleaning/food supplies
- See each person's equal share and how much money they have left over
- See an affordability status for each person, based on the U.S. housing department's (HUD) cost-burden limits:
  - **Affordable:** bills are 30% of income or less
  - **Cost-burdened:** over 30%, up to 50%
  - **Severely cost-burdened:** over 50%
- Get a clear message if something is missing
- Miscellaneous expenses are added to the shared total and split evenly
- Every calculation is saved to a text file (`results.txt`)
- Compare this month's total spending to an earlier month

## Example

| Roommate | Monthly income | Personal bills | Share | Left over | % of income | Status |
|---|---|---|---|---|---|---|
| Ana | $4,000 | $0 | $925.00 | $3,075.00 | 23.1% | Affordable |
| Ben | $2,500 | $0 | $925.00 | $1,575.00 | 37.0% | Cost-burdened |
| Cara | $6,000 | $1,200 | $925.00 | $3,875.00 | 35.4% | Cost-burdened |

Shared bills: rent $2,400, utilities $180, internet $75, supplies $120 (total $2,775).
Everyone pays the same share. Ben is cost-burdened because he earns the least. Cara earns the most, but her car and student loans push her over the limit too.

## Getting Started

### What you need

- **Python 3** ([python.org/downloads](https://www.python.org/downloads/))
- **VS Code** (or any code editor) and a web browser
- Access to this repository (new to GitHub? see [GITHUB_BASICS.md](GITHUB_BASICS.md))

### Install and run

1. **Get the project:** in GitHub Desktop, **File → Clone repository** → choose this project → **Clone**.
2. **Open a terminal in the project:** in VS Code, **File → Open Folder** → choose the project, then **Terminal → New Terminal**.
3. **Install what the project needs** (first time only):

   | Mac | Windows |
   |---|---|
   | `pip3 install -r requirements.txt` | `pip install -r requirements.txt` |

4. **Start the app:**

   | Mac | Windows |
   |---|---|
   | `python3 app.py` | `python app.py` |

5. Your browser **opens the app by itself** at http://127.0.0.1:5000. If it doesn't, open that link.

> Opening `templates/index.html` directly shows the page, but **Calculate Bills** only works while `python3 app.py` is running, because the math happens in Python.
6. **To stop it**, click in the terminal and press **Control + C** (same on Mac and Windows).

### Using the app

1. Fill in each roommate's **name**, **monthly income**, and **personal bills** (leave personal bills blank if they have none).
2. Click **+ Add roommate** for more people, or **×** to remove one. The page starts with two rows, so remove any row you aren't using.
3. Fill in the shared monthly bills, plus **Miscellaneous** if there are any other costs.
4. Optional: type a **month** like `2026-11`. If you leave it empty, the current month is used.
5. Click **Calculate Bills**.
6. To compare months, calculate an earlier month first (like `2026-11`), then a later one (like `2026-12`). A comparison message appears under the totals.

### Saved files

Each time you click **Calculate Bills**, the app creates or updates two files in the project folder:

- `results.txt`: a readable summary of every calculation
- `history.json`: the total spent each month, used for the comparison

Both are made automatically and are ignored by Git, so each person gets their own copy.
## Project Structure

```
roommate-bill-splitter/
├── app.py               # Python: runs the website and does the math
├── requirements.txt     # List of packages to install (Flask)
├── templates/
│   └── index.html       # HTML: the page
├── static/
│   ├── style.css        # CSS: the styling
│   └── function.js      # JavaScript: sends the form to Python and shows results
├── HOW_IT_WORKS.md      # Beginner guide to the code
└── GITHUB_BASICS.md     # Beginner guide to GitHub
```

## Learn the Basics

New to the code or to GitHub? Start here:

- **[HOW_IT_WORKS.md](HOW_IT_WORKS.md)**: what each language does and how the files connect
- **[GITHUB_BASICS.md](GITHUB_BASICS.md)**: how we work together on GitHub, plus deleting, sharing, and privacy

## Future Ideas

- A live total while typing
- Adding and removing bill types
- An option to split by income instead of evenly

## Team

Built by our CS 100 group. Each person's contributions are in the repository's commit history.
