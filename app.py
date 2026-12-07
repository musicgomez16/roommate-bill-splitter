# Roommate Bill Splitter: runs the website and does the math.

# import loads extra tools (modules), like 'import math' from class.
# os lets Python check settings on the computer (used at the bottom).
import os
# webbrowser lets Python open a web page in your browser.
import webbrowser
# Flask is an add-on that lets Python run a website. From it we use:
#   Flask           - creates the website
#   render_template - sends the HTML page to the browser
#   request         - holds what the browser sent to Python
#   jsonify         - packs Python's answer so JavaScript can read it
from flask import Flask, render_template, request, jsonify

# Create the website. __name__ is this file's name, so Flask knows
# where to find the templates and static folders.
app = Flask(__name__)
app.json.sort_keys = False  # keep bills in the order entered


# Label how affordable someone's bills are, based on the percent of income
# (30% and 50% are the U.S. housing department's cost-burden limits)
def affordability(percent):
    # percent = (share + personal bills) as a % of income.
    # Only the first true branch runs, just like if / elif / else in class.
    if percent <= 30:
        return "Affordable"
    elif percent <= 50:
        return "Cost-burdened"
    else:
        return "Severely cost-burdened"


# Money a roommate has left after their share and their personal bills
def leftover(income, share, personal):
    # Example: 2500 - 925 - 0 = 1575 left over.
    return income - share - personal


# Show the web page
# @app.route connects a web address to the function right below it.
# "/" is the homepage, so opening http://127.0.0.1:5000 runs home().
@app.route("/")
def home():
    return render_template("index.html")


# Do the math when the Calculate button is clicked
# "/calculate" is the address JavaScript sends the form to.
# POST means the browser is SENDING data to Python, not just asking for a page.
@app.route("/calculate", methods=["POST"])
def calculate():
    # The form arrives as JSON (text shaped like a Python dictionary).
    # get_json() turns it into a real dictionary with two keys:
    #   data["roommates"] - a list of dictionaries (name, income, personal)
    #   data["bills"]     - a dictionary of bill names and amounts
    data = request.get_json()
    roommates = data["roommates"]
    bills = data["bills"]

    # Check the input
    # If something is wrong, send back an error message instead of an answer.
    # 400 is a web code meaning "bad input", so JavaScript knows to show the error.
    if len(roommates) == 0:
        return jsonify(error="Add at least one roommate."), 400

    # None means the box was empty or wasn't a number.
    for roommate in roommates:
        if roommate["name"] == "" or roommate["income"] is None or roommate["income"] <= 0:
            return jsonify(error="Each roommate needs a name and a monthly income."), 400
        if roommate["personal"] is None or roommate["personal"] < 0:
            return jsonify(error=f"{roommate['name']}'s personal bills must be 0 or more."), 400

    for bill in bills:
        if bills[bill] is None or bills[bill] < 0:
            return jsonify(error=f"{bill} must be 0 or more."), 400

    # Split the shared bills evenly
    # bills.values() gives just the amounts; sum() adds them up.
    total = sum(bills.values())
    share = total / len(roommates)

    # Work out each roommate's results
    # An empty list we fill with one dictionary per roommate.
    results = []
    for roommate in roommates:
        income = roommate["income"]
        personal = roommate["personal"]
        # round(x, 1) keeps 1 decimal place, like 37.0.
        percent = round((share + personal) / income * 100, 1)
        results.append({
            "name": roommate["name"],
            "personal": personal,
            "percent": percent,
            "status": affordability(percent),
            "left": leftover(income, share, personal)
        })

    # Send the answers back to JavaScript, which shows them on the page.
    return jsonify(total=total, share=share, roommates=results)


# This part only runs when you start this file with python3 app.py.
if __name__ == "__main__":
    # Open the app in the browser (only once, not again on auto-restart)
    # (Debug mode starts Python twice; this check stops a second browser tab.)
    if os.environ.get("WERKZEUG_RUN_MAIN") != "true":
        webbrowser.open("http://127.0.0.1:5000")
    # Start the website. debug=True restarts it by itself when you save
    # a change, and shows helpful error messages in the terminal.
    app.run(debug=True)
