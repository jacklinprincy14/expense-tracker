
from flask import Flask, request, redirect

app = Flask(__name__)

expenses = []

@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        amount = request.form.get("amount", "").strip()

        if name and amount:
            try:
                amount = float(amount)

                if amount > 0:
                    expenses.append({
                        "name": name,
                        "amount": amount
                    })
            except ValueError:
                pass

        return redirect("/")

    total = sum(item["amount"] for item in expenses)

    items = ""

    for index, expense in enumerate(expenses):
        items += f"""
        <li>
            {expense['name']} - Rs. {expense['amount']:.2f}
            <a href="/delete/{index}">Delete</a>
        </li>
        """

    return f"""
    <html>
    <head>
        <title>Expense Tracker</title>
    </head>

    <body style="font-family:Arial; margin:40px">

        <h1>My Personal Expense Tracker - Version 2</h1>
        <p>Welcome! Manage your daily expenses easily.</p>

        <form method="post">
            <input name="name"
                   placeholder="Expense Name" required>

            <input name="amount"
                   type="number"
                   step="0.01"
                   min="0.01"
                   placeholder="Amount" required>

            <button type="submit">Add Expense</button>
        </form>

        <h2>My Expenses</h2>

        <ul>
            {items}
        </ul>

        <h2>Total Expense: Rs. {total:.2f}</h2>

    </body>
    </html>
    """

@app.route("/delete/<int:index>")
def delete(index):

    if 0 <= index < len(expenses):
        expenses.pop(index)

    return redirect("/")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
