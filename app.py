# Roommate Bill Splitter: runs the website and does the math.

from flask import Flask, render_template, request, jsonify

app = Flask(__name__)
app.json.sort_keys = False  # keep bills in the order entered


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
        return jsonify(error="Enter at least one roommate."), 400

    for roommate in roommates:
        if roommate["name"] == "" or roommate["income"] is None or roommate["income"] <= 0:
            return jsonify(error="Each line needs a name and an income, like: Alex, 3000"), 400

    for bill in bills:
        if bills[bill] is None or bills[bill] < 0:
            return jsonify(error=f"{bill} must be 0 or more."), 400

    # Split the bills evenly
    total = sum(bills.values())
    share = total / len(roommates)

    results = []
    for roommate in roommates:
        percent = round(share / roommate["income"] * 100, 1)
        results.append({
            "name": roommate["name"],
            "share": share,
            "percent": percent
        })

    return jsonify(total=total, bills=bills, roommates=results)


if __name__ == "__main__":
    app.run(debug=True)
