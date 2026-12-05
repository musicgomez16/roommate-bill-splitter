# How Our Project Works

A beginner-friendly guide to how the Roommate Bill Splitter is built: what each language does and how the files connect.

To install and run the app, see the [README](README.md). To learn how we use GitHub, see [GITHUB_BASICS.md](GITHUB_BASICS.md).

---

## Part 1: The Four Languages

Our website uses four languages. Each one has its own job.

| Language | Its job | Our file |
|---|---|---|
| **HTML** | What's on the page: headings, text boxes, buttons | `templates/index.html` |
| **CSS** | How it looks: colors, fonts, spacing, layout | `static/style.css` |
| **JavaScript** | Makes the page react: reads what you typed, sends it to Python, shows the answer | `static/function.js` |
| **Python** | Does the math and runs the website | `app.py` |

### A simple way to picture it: a restaurant

- **HTML** is the **menu and the tables**. It's what the customer sees.
- **CSS** is the **decoration**. Same restaurant, but it looks nice.
- **JavaScript** is the **waiter**. It takes your order to the kitchen and brings the food back.
- **Python** is the **kitchen**. That's where the actual cooking (the math) happens.

---

## Part 2: Each Language Up Close

### HTML: the structure

HTML uses **tags** in angle brackets. Most tags come in pairs: an opening tag and a closing tag with a `/`.

```html
<h1>Roommate Bill Splitter</h1>
<label for="rent">Rent ($)</label>
<input type="number" id="rent">
<button onclick="calculateBills()">Calculate Bills</button>
```

- `<h1>` is the biggest heading.
- `<input>` is a box you can type in. The `id="rent"` gives it a name so JavaScript can find it later.
- `<button onclick="calculateBills()">` means "when clicked, run the JavaScript function called `calculateBills`."

### CSS: the style

CSS picks something on the page and says how it should look.

```css
button {
    background-color: #3b6ea5;
    color: white;
    border-radius: 8px;
}
```

This means: "every `button` gets a blue background, white text, and rounded corners."

- A plain word like `button` or `h1` styles **every** one of that tag.
- A dot, like `.row`, styles anything with `class="row"`.
- A `#`, like `#result`, styles the one thing with `id="result"`.

### JavaScript: the connector

When you click **Calculate Bills**, JavaScript:

1. **Reads** what you typed:
   ```javascript
   document.getElementById("rent").value
   ```
   That finds the box with `id="rent"` and gets its value.
2. **Sends** it to Python:
   ```javascript
   fetch("/calculate", { method: "POST", ... })
   ```
3. **Puts** the answer back on the page:
   ```javascript
   document.getElementById("result").innerHTML = result;
   ```

### Python: the brain

`app.py` uses a tool called **Flask**. Flask is not a language. It's an add-on for Python that lets Python run a website.

```python
@app.route("/")
def home():
    return render_template("index.html")
```
"When someone visits the homepage, show them `index.html`."

```python
@app.route("/calculate", methods=["POST"])
def calculate():
    ...
    total = sum(bills.values())
    share = total / len(roommates)
```
"When JavaScript sends numbers to `/calculate`, add up the bills and divide by the number of roommates."

Two smaller functions handle the affordability part:

```python
def affordability(percent):
    if percent <= 30:
        return "Affordable"
    elif percent <= 50:
        return "Cost-burdened"
    else:
        return "Severely cost-burdened"

def leftover(income, share, personal):
    return income - share - personal
```
"Turn a percent into a label" and "work out the money left after all bills." `calculate()` calls both for every roommate.

Before the math, `app.py` also **checks the input**. If a roommate is missing a name or income, or a bill is negative, Python sends back an error message instead of an answer, and JavaScript shows that message on the page.

### What about Java?

**Java is a separate language from JavaScript.** The similar name came from marketing in the 1990s, when Java was popular. They aren't related.

| | **Java** | **JavaScript** |
|---|---|---|
| Where it runs | On a computer or server, as its own program | Inside web browsers (and on servers with Node.js) |
| Common uses | Android apps, big business systems, Minecraft (Java Edition), backend servers | Making websites interactive |
| Needs compiling? | Yes. The code is turned into a program before it runs | No. The browser runs it directly |
| Variable types | Must be declared: `int`, `double`, `String` | Not declared: just `let` or `const` |
| Used in our project? | ❌ No | ✅ Yes (`static/function.js`) |

Java could have replaced **Python** as the server side of a website (with a tool like Spring Boot), but it can't run inside a web page. That's why our project uses JavaScript in the browser.

Here's the **same calculation in all three languages** we've talked about:

**Python** (what our project uses for the math)
```python
total = 2400 + 180 + 75 + 120
share = total / 3
print(f"Each roommate pays ${share:.2f}")
```

**JavaScript** (what our project uses in the browser)
```javascript
const total = 2400 + 180 + 75 + 120;
const share = total / 3;
console.log(`Each roommate pays $${share.toFixed(2)}`);
```

**Java** (not in our project, shown for comparison)
```java
public class BillSplitter {
    public static void main(String[] args) {
        double total = 2400 + 180 + 75 + 120;
        double share = total / 3;
        System.out.printf("Each roommate pays $%.2f%n", share);
    }
}
```

Things to notice:
- **Java and JavaScript** both end lines with `;` and use `{ }` for blocks. Python uses indentation instead.
- **Java** makes you say the type of every variable (`double` means a decimal number) and wrap everything in a `class`.
- If you know one of these, the others look familiar. Loops, `if` statements, and functions work the same way in all three.

---

## Part 3: How Everything Connects

### Why the folders are named `templates` and `static`

Flask only looks in folders with these exact names:
- `templates` holds the HTML (Flask "fills in" parts of it before sending it).
- `static` holds files sent exactly as they are: CSS, JavaScript, and images.

### How the files find each other

The HTML points to the CSS and JavaScript by name:

```html
<link rel="stylesheet" href="../static/style.css">
<script src="../static/function.js"></script>
```

`../` means "go up one folder." `index.html` is inside `templates`, so `../static/style.css` means "leave `templates`, then go into `static`."

**Names must match exactly**, including capital letters. If the HTML says `style.css` but the file is called `Style.css`, the page can't find it.

### What happens step by step

1. You run `python3 app.py`. Python starts a small web server on your computer.
2. Python opens **http://127.0.0.1:5000** in your browser. (`127.0.0.1` means "this computer.")
3. Python sends `index.html`. The browser sees the links inside it and loads `style.css` and `function.js`.
4. You type roommates and bills, then click **Calculate Bills**.
5. JavaScript collects what you typed and sends it to Python at `/calculate`.
6. Python checks the input, does the math, and sends the answers back (or an error message if something's missing).
7. JavaScript shows the answers or the error on the page.

```
 Browser                                   Your computer
 ┌──────────────────────────┐              ┌─────────────────┐
 │ HTML (what you see)      │              │                 │
 │ CSS  (how it looks)      │  numbers →   │  Python app.py  │
 │ JavaScript (the waiter)  │  ← answers   │  (the math)     │
 └──────────────────────────┘              └─────────────────┘
```

---

## Part 4: Try It Yourself

The best way to learn is to change something small and see what happens. Start the app (see the [README](README.md)), then try one of these:

| Try this | In this file | What you'll see |
|---|---|---|
| Change `background-color: #3b6ea5;` under `button` to `#a53b6e` | `static/style.css` | The button turns pink |
| Change the text inside `<h1>...</h1>` | `templates/index.html` | The page title changes |
| Change `Shared bills:` to `Household bills:` | `static/function.js` | The results wording changes |
| Leave a roommate's income blank and click **Calculate Bills** | (on the page) | Python's error message appears |

After each change, save the file and refresh the browser with **Command + Shift + R** (Mac) or **Ctrl + Shift + R** (Windows). A normal refresh sometimes shows the old version.

When you save `app.py`, the app restarts by itself. That's what `debug=True` at the bottom of `app.py` does. If the terminal shows an error after a change, that's Python telling you what went wrong.

If you don't want to keep a change, right-click the file in GitHub Desktop → **Discard changes** (see [GITHUB_BASICS.md](GITHUB_BASICS.md)).
