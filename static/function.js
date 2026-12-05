// Adds roommate rows, sends the form to Python, and shows the results.

// Add one empty roommate row to the form
function addRoommate() {
    const row = document.createElement("div");
    row.className = "roommate";
    row.innerHTML = `
        <input type="text" class="name" placeholder="Name" aria-label="Name">
        <input type="number" class="income" placeholder="Monthly income" min="0" step="0.01" aria-label="Monthly income">
        <input type="number" class="personal" placeholder="Personal bills" min="0" step="0.01" aria-label="Personal bills">
        <button type="button" class="remove" onclick="this.parentElement.remove()" aria-label="Remove roommate">×</button>
    `;
    document.getElementById("roommate-list").appendChild(row);
}

// Show a number as money with commas, like $2,775.00
function money(amount) {
    return "$" + amount.toLocaleString("en-US", { minimumFractionDigits: 2, maximumFractionDigits: 2 });
}

async function calculateBills() {
    // Read each roommate row
    const roommates = [];
    document.querySelectorAll(".roommate").forEach(row => {
        roommates.push({
            name: row.querySelector(".name").value.trim(),
            income: Number(row.querySelector(".income").value),
            personal: Number(row.querySelector(".personal").value)
        });
    });

    // Read the shared bills
    const bills = {
        "Rent": Number(document.getElementById("rent").value),
        "Utilities": Number(document.getElementById("utilities").value),
        "Internet": Number(document.getElementById("internet").value),
        "Cleaning/Food Supplies": Number(document.getElementById("supplies").value)
    };

    // Send them to Python (app.py) and wait for the answer
    let response;
    try {
        response = await fetch("/calculate", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ roommates: roommates, bills: bills })
        });
    } catch (error) {
        // Python isn't running (for example, the file was opened directly)
        document.getElementById("result").innerHTML =
            `<p class="error">Python isn't running. In the terminal, run python3 app.py, and the app will open in your browser.</p>`;
        return;
    }

    const data = await response.json();

    if (!response.ok) {
        document.getElementById("result").innerHTML = `<p class="error">${data.error}</p>`;
        return;
    }

    // Show the totals, then one table row per roommate
    let result = `<p class="summary">Shared bills: <strong>${money(data.total)}</strong>
                  · Each roommate pays <strong>${money(data.share)}</strong></p>`;

    result += `<div class="table-wrap"><table>
        <tr><th>Roommate</th><th>Personal bills</th><th>Left over</th><th>Status</th></tr>`;

    data.roommates.forEach(roommate => {
        let badge = "bad";
        if (roommate.status === "Affordable") {
            badge = "ok";
        } else if (roommate.status === "Cost-burdened") {
            badge = "warn";
        }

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

    document.getElementById("result").innerHTML = result;
}

// Start with two empty roommate rows
addRoommate();
addRoommate();
