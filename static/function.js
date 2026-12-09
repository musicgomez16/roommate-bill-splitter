// Adds roommate rows, sends the form to Python, and shows the results.

// Add one empty roommate row to the form
function addRoommate() {
    // const makes a variable that won't be replaced (like a normal variable in Python).
    // createElement makes a new, empty <div> box that isn't on the page yet.
    const row = document.createElement("div");
    // Give it the class "roommate" so the CSS styles it and calculateBills() can find it.
    row.className = "roommate";
    // innerHTML fills the box with HTML. Backticks ` ` hold text over several lines
    // (like Python's triple quotes). Each row gets 3 input boxes and an × button.
    // onclick="this.parentElement.remove()" means: when × is clicked, remove its row.
    // aria-label is a name that screen readers say out loud, for people who can't see the page.
    row.innerHTML = `
        <input type="text" class="name" placeholder="Name" aria-label="Name">
        <input type="number" class="income" placeholder="Monthly income" min="0" step="0.01" aria-label="Monthly income">
        <input type="number" class="personal" placeholder="Personal bills" min="0" step="0.01" aria-label="Personal bills">
        <button type="button" class="remove" onclick="this.parentElement.remove()" aria-label="Remove roommate">×</button>
    `;
    // Find the empty list in the HTML (id="roommate-list") and add this row to the end of it.
    document.getElementById("roommate-list").appendChild(row);
}

// Show a number as money with commas, like $2,775.00
function money(amount) {
    // toLocaleString("en-US") adds the commas; the options keep exactly 2 decimal places.
    return "$" + amount.toLocaleString("en-US", { minimumFractionDigits: 2, maximumFractionDigits: 2 });
}

// Runs when the Calculate Bills button is clicked (see onclick in index.html).
// async means this function has to wait for Python's answer partway through.
async function calculateBills() {
    // Read each roommate row
    // An empty list, like roommates = [] in Python.
    const roommates = [];
    // querySelectorAll finds every element with class "roommate" (every roommate row).
    // .forEach(row => { ... }) is JavaScript's for loop, like 'for row in rows:' in Python.
    document.querySelectorAll(".roommate").forEach(row => {
        // push adds to the end of a list, like append() in Python.
        // { } here is an object: JavaScript's version of a Python dictionary.
        // .value is what was typed, .trim() removes extra spaces, Number() is like float().
        roommates.push({
            name: row.querySelector(".name").value.trim(),
            income: Number(row.querySelector(".income").value),
            personal: Number(row.querySelector(".personal").value)
        });
    });

    // Read the shared bills
    // Another object (dictionary): each bill name is a key, and the amount is its value.
    // document is the whole web page; getElementById("rent") finds the box with id="rent".
    const bills = {
        "Rent": Number(document.getElementById("rent").value),
        "Utilities": Number(document.getElementById("utilities").value),
        "Internet": Number(document.getElementById("internet").value),
        "Cleaning/Food Supplies": Number(document.getElementById("supplies").value)
    };

    // Read the miscellaneous box and the month box
    // An empty number box gives 0, and an empty month means Python uses this month.
    const misc = Number(document.getElementById("misc").value);
    const month = document.getElementById("month").value.trim();

    // Send them to Python (app.py) and wait for the answer
    // let makes a variable that can be changed later.
    let response;
    // try / catch works like try / except in Python.
    try {
        // fetch sends the data to Python's /calculate address, and await waits for the answer.
        // POST = sending data. headers tells Python the data is JSON.
        // JSON.stringify turns the list and objects into text so they can travel.
        response = await fetch("/calculate", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ roommates: roommates, bills: bills, misc: misc, month: month })
        });
    } catch (error) {
        // Python isn't running (for example, the file was opened directly)
        document.getElementById("result").innerHTML =
            `<p class="error">Python isn't running. In the terminal, run python3 app.py, and the app will open in your browser.</p>`;
        return;
    }

    // Turn Python's answer (JSON text) back into an object JavaScript can use.
    const data = await response.json();

    // ! means not (like 'not' in Python). If Python sent an error, show it and stop.
    if (!response.ok) {
        document.getElementById("result").innerHTML = `<p class="error">${data.error}</p>`;
        return;
    }

    // Show the totals, then one table row per roommate
    // Build the results as one long string of HTML, then put it on the page at the end.
    // ${ } inside backticks works like { } in a Python f-string.
    let result = `<p class="summary">Shared bills: <strong>${money(data.total)}</strong>
                  · Each roommate pays <strong>${money(data.share)}</strong></p>`;

    // Show the miscellaneous amount and how much everyone spent in total (shared + personal bills).
    result += `<p class="summary">Miscellaneous: <strong>${money(data.misc)}</strong>
               · Total spent by everyone in ${data.month}: <strong>${money(data.spent)}</strong></p>`;

    // data.comparison is null (like None in Python) when no earlier month is saved yet.
    if (data.comparison === null) {
        result += `<p class="note">No earlier month saved yet, so there is nothing to compare with.</p>`;
    } else {
        result += `<p class="summary">${data.comparison.message}</p>`;
    }

    // += adds more text to the end, same as in Python. <tr> = table row, <th> = header cell.
    result += `<div class="table-wrap"><table>
        <tr><th>Roommate</th><th>Personal bills</th><th>Left over</th><th>Status</th></tr>`;

    // Loop through each roommate's results from Python.
    data.roommates.forEach(roommate => {
        // Pick the badge color: ok = green, warn = yellow, bad = red (see .badge in style.css).
        // === means equal to (like == in Python), and else if is like elif.
        let badge = "bad";
        if (roommate.status === "Affordable") {
            badge = "ok";
        } else if (roommate.status === "Cost-burdened") {
            badge = "warn";
        }

        // One table row per roommate. <td> = one cell.
        // condition ? A : B means 'if condition, use A, otherwise B': money left below 0 turns red.
        result += `<tr>
            <td>${roommate.name}</td>
            <td>${money(roommate.personal)}</td>
            <td class="${roommate.left < 0 ? "negative" : ""}">${money(roommate.left)}</td>
            <td><span class="badge ${badge}">${roommate.status}</span>
                <span class="percent">${roommate.percent}% of income</span></td>
        </tr>`;
    });

    result += `</table></div>`;
    result += `<p class="note">Status counts each roommate's share of the shared bills plus their personal bills. Over 30% of income is cost-burdened; over 50% is severely cost-burdened.</p>`;

    // Put all the results inside <div id="result"> on the page.
    document.getElementById("result").innerHTML = result;
}

// Start with two empty roommate rows
addRoommate();
addRoommate();
