# Roommate Bill Splitter: runs the website and does the math.

# import loads extra tools (modules), like 'import math' from class.
# os lets Python check settings on the computer (used at the bottom).
import os
# webbrowser lets Python open a web page in your browser.
import json
from datetime import datetime
from flask import Flask, render_template, request, jsonify
import webbrowser
# Flask lets python run a website. we use 4 things from it:
#   Flask           - makes the websitex
#   render_template - sends the HTML page to the browser
#   request         - holds what the browser sent to Python
#   jsonify         - turns python's answer into json so javascript can read it

#  __name__ tells Flask where our templates and static folders are
app = Flask(__name__)
app.json.sort_keys = False  # keep bills in the order entered

REPORT_FILE = "results.txt"    # readable text file of every calculation
HISTORY_FILE = "history.json"  # total spent each month, used for comparing

# says how affordable someone's bills are based on percent of income
# (30% and 50% are the US housing department's cost-burden limits)
def affordability(percent):
    # percent = (share + personal bills) as a % of income.
   # only the first true one runs
    if percent <= 30:
        return "Affordable"
    elif percent <= 50:
        return "Cost-burdened"
    else:
        return "Severely cost-burdened"


# money a roommate has left after their share and their personal bills
def leftover(income, share, personal):
    # Example: 2500 - 925 - 0 = 1575 left over.
    return income - share - personal

#  gets the saved monthly totals (empty dictionary if there's no file yet)
def load_history():
    if not os.path.exists(HISTORY_FILE):
        return {}
    try:
        with open(HISTORY_FILE, "r") as file:
            return json.load(file)
    except json.JSONDecodeError:
        return {}


# remember how much was spent in a month, like {"2026-11": 3075.0}
def save_history(month, spent):
    history = load_history()
    history[month] = spent
    with open(HISTORY_FILE, "w") as file:
        json.dump(history, file, indent=2)


# compares this months spending to the most recent earlier month we saved
def compare_months(month, spent):
    history = load_history()
    # "YYYY-MM" text sorts in date order, so < means an earlier month
    earlier = [m for m in history if m < month]
    if len(earlier) == 0:
        return None  # nothing to compare with yet

    previous_month = max(earlier)
    previous_spent = history[previous_month]
    difference = spent - previous_spent

    if previous_spent > 0:
        percent_change = round(difference / previous_spent * 100, 1)
    else:
        percent_change = None

    if difference > 0:
        message = f"You spent ${difference:,.2f} more than in {previous_month}."
    elif difference < 0:
        message = f"You spent ${-difference:,.2f} less than in {previous_month}."
    else:
        message = f"You spent the same as in {previous_month}."

    return {
        "previous_month": previous_month,
        "previous_spent": previous_spent,
        "difference": difference,
        "percent_change": percent_change,
        "message": message
    }


# # adds this calculation to the end of results.txt
def save_report(month, bills, misc, total, share, spent, results, comparison):
    lines = []
    lines.append("=" * 40)
    lines.append(f"Month: {month}")
    lines.append(f"Saved: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    lines.append("")
    lines.append("Shared bills:")
    for name in bills:
        lines.append(f"  {name}: ${bills[name]:,.2f}")
    lines.append(f"  Miscellaneous: ${misc:,.2f}")
    lines.append(f"Shared total: ${total:,.2f}")
    lines.append(f"Each person's shared share: ${share:,.2f}")
    lines.append("")
    lines.append("Roommates:")
    for r in results:
        lines.append(
            f"  {r['name']}: personal ${r['personal']:,.2f}, "
            f"{r['percent']}% of income ({r['status']}), "
            f"${r['left']:,.2f} left"
        )
    lines.append("")
    lines.append(f"Total spent by everyone this month: ${spent:,.2f}")
    if comparison is None:
        lines.append("Comparison: no earlier month saved yet.")
    else:
        lines.append(f"Comparison: {comparison['message']}")
    lines.append("")

    with open(REPORT_FILE, "a") as file:
        file.write("\n".join(lines) + "\n")


# Show the web page
# "/" is the homepage, so opening http://127.0.0.1:5000 runs home().
@app.route("/")
def home():
    return render_template("index.html")


# does the math when Calculate is clicked
# "/calculate" is where javascript sends the form
# POST means the browser is sending data to python, not just asking for a page
@app.route("/calculate", methods=["POST"])
def calculate():
    # the form comes in as json, get_json() turns it into a dictionary:
    # data["roommates"] - list of dictionaries (name, income, personal)
    # data["bills"]     - dictionary of bill names and amounts
    data = request.get_json()
    roommates = data["roommates"]
    bills = data["bills"]
    misc = data.get("misc", 0)  # miscellaneous expenses (optional)
    month = data.get("month") or datetime.now().strftime("%Y-%m")  # like 2026-12

    # check the input before doing any of the math
    if len(roommates) == 0:
        return jsonify(error="Add at least one roommate."), 400

    for roommate in roommates:
        if roommate["name"] == "" or roommate["income"] is None or roommate["income"] <= 0:
            return jsonify(error="Each roommate needs a name and a monthly income."), 400
        if roommate["personal"] is None or roommate["personal"] < 0:
            return jsonify(error=f"{roommate['name']}'s personal bills must be 0 or more."), 400

    for bill in bills:
        if bills[bill] is None or bills[bill] < 0:
            return jsonify(error=f"{bill} must be 0 or more."), 400

    if misc is None:
        misc = 0  # a blank miscellaneous box counts as $0
    if misc < 0:
        return jsonify(error="Miscellaneous expenses must be 0 or more."), 400

    try:
        datetime.strptime(month, "%Y-%m")
    except ValueError:
        return jsonify(error="Month must look like 2026-12."), 400

    # add up the shared bills plus misc, then split evenly
    total = sum(bills.values()) + misc
    share = total / len(roommates)

    # work out each roommate's results
    # one dictionary per roommate
    results = []
    for roommate in roommates:
        income = roommate["income"]
        personal = roommate["personal"]
        # round(x, 1) keeps 1 decimal place
        percent = round((share + personal) / income * 100, 1)
        results.append({
            "name": roommate["name"],
            "personal": personal,
            "percent": percent,
            "status": affordability(percent),
            "left": leftover(income, share, personal)
        })

    spent = total + sum(r["personal"] for r in results)

    #compare with an earlier month first then save this one
    comparison = compare_months(month, spent)
    save_report(month, bills, misc, total, share, spent, results, comparison)
    save_history(month, spent)

    return jsonify(
        month = month,
        total =total,
        misc = misc,
        share = share,
        spent = spent,
        comparison = comparison,
        roommates = results
    )


# only runs when we start the file with python3 app.py
if __name__ == "__main__":
   # debug mode starts python twice, this check stops a second browser tab
    if os.environ.get("WERKZEUG_RUN_MAIN") != "true":
        webbrowser.open("http://127.0.0.1:5000")
    #debug=True restarts the app when we save and shows errors in the terminal
    app.run(debug=True)
