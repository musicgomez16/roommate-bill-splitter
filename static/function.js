// Sends the form to Python and shows the results.

async function calculateBills() {
    // Read the roommates: one per line, "Name, Income"
    const lines = document.getElementById("roommates").value.trim().split("\n");

    const roommates = lines.map(line => {
        const [name, income] = line.split(",");
        return { name: name.trim(), income: Number(income) };
    });

    // Read the bills
    const bills = {
        "Rent": Number(document.getElementById("rent").value),
        "Utilities": Number(document.getElementById("utilities").value),
        "Internet": Number(document.getElementById("internet").value),
        "Cleaning/Food Supplies": Number(document.getElementById("supplies").value)
    };

    // Send them to Python (app.py) and wait for the answer
    const response = await fetch("/calculate", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ roommates: roommates, bills: bills })
    });

    const data = await response.json();

    if (!response.ok) {
        document.getElementById("result").textContent = data.error;
        return;
    }

    // Show the results as plain lines of text
    let result = `<p>Total: $${data.total.toFixed(2)}</p>`;

    data.roommates.forEach(roommate => {
        result += `<p>${roommate.name} pays $${roommate.share.toFixed(2)} (${roommate.percent}% of income)</p>`;
    });

    document.getElementById("result").innerHTML = result;
}
