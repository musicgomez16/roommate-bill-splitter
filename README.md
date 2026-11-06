# Roommate Bill Splitter

A web app that splits a household's monthly bills evenly between roommates and shows what percent of each person's income their share takes up.

**NJIT · CS 100 · Fall 2026 · Group Project**
Built with HTML, CSS, JavaScript, and Python (Flask).

## Why We Built It

Roommates usually split bills evenly, but they rarely earn the same amount. An equal share can be a small part of one person's income and a big part of another's. This app makes that difference easy to see.

## Features

- Enter any number of roommates and their monthly incomes
- Enter rent, utilities, internet, and cleaning/food supplies
- See the household total, each person's equal share, and that share as a percent of their income
- Get a clear message if something is missing

## Example

| Roommate | Monthly income | Pays | % of income |
|---|---|---|---|
| Ana | $4,000 | $925.00 | 23.1% |
| Ben | $2,500 | $925.00 | 37.0% |
| Cara | $6,000 | $925.00 | 15.4% |

Bills: rent $2,400, utilities $180, internet $75, supplies $120 (total $2,775).
Everyone pays the same amount, but for Ben it's more than a third of his income.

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

5. **Open** http://127.0.0.1:5000 in your browser.
6. **To stop it**, click in the terminal and press **Control + C** (same on Mac and Windows).

### Using the app

1. In the roommate box, type **one roommate per line** as `Name, Income`:
   ```
   Ana, 4000
   Ben, 2500
   Cara, 6000
   ```
2. Fill in the four monthly bills.
3. Click **Calculate Bills**.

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

- A more interactive program/application
- Results shown in a table
- Money formatted with commas
- A live total while typing
- Adding and removing bill types
- An option to split by income instead of evenly

## Team

Built by our CS 100 group. Each person's contributions are in the repository's commit history.
