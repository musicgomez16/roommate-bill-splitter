# Roommate Bill Splitter: runs the website and does the math.

import os
import webbrowser
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)
app.json.sort_keys = False  # keep bills in the order entered


# Label how affordable someone's bills are, based on the percent of income
# (30% and 50% are the U.S. housing department's cost-burden limits)
def affordability(percent):
    if percent <= 30:
        return "Affordable"
    elif percent <= 50:
        return "Cost-burdened"
    else:
        return "Severely cost-burdened"


# Money a roommate has left after their share and their personal bills
def leftover(income, share, personal):
    return income - share - personal


# Show the web page
@app.route("/")
def home():
    return render_template("index.html")


# Do the math when the Calculate button is clicked
@app.route("/calculate", methods=["POST"])
def calculate():
    data = request.get_json()
    roommates = data["roommates"]
    bills = data["bills"]

    # Check the input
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

    # Split the shared bills evenly
    total = sum(bills.values())
    share = total / len(roommates)

    # Work out each roommate's results
    results = []
    for roommate in roommates:
        income = roommate["income"]
        personal = roommate["personal"]
        percent = round((share + personal) / income * 100, 1)
        results.append({
            "name": roommate["name"],
            "personal": personal,
            "percent": percent,
            "status": affordability(percent),
            "left": leftover(income, share, personal)
        })

    return jsonify(total=total, share=share, roommates=results)


if __name__ == "__main__":
    # Open the app in the browser (only once, not again on auto-restart)
    if os.environ.get("WERKZEUG_RUN_MAIN") != "true":
        webbrowser.open("http://127.0.0.1:5000")
    app.run(debug=True)
