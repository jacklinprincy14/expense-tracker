
from flask import Flask, request, redirect
from html import escape

app = Flask(__name__)

expenses = []

@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        amount = request.form.get("amount", "").strip()
        category = request.form.get("category", "Other")

        if name and amount:
            try:
                amount = float(amount)

                if amount > 0:
                    expenses.append({
                        "name": name,
                        "amount": amount,
                        "category": category
                    })
            except ValueError:
                pass

        return redirect("/")

    total = sum(item["amount"] for item in expenses)
    count = len(expenses)

    category_icons = {
        "Food": "🍔",
        "Travel": "🚕",
        "Shopping": "🛍️",
        "Bills": "💡",
        "Education": "📚",
        "Other": "📦"
    }

    items = ""

    for index, expense in enumerate(expenses):
        name = escape(expense["name"])
        category = escape(expense["category"])
        icon = category_icons.get(expense["category"], "📦")

        items += f"""
        <div class="transaction">
            <div class="transaction-left">
                <div class="transaction-icon">{icon}</div>
                <div>
                    <h3>{name}</h3>
                    <p>{category}</p>
                </div>
            </div>

            <div class="transaction-right">
                <strong>₹{expense['amount']:,.2f}</strong>
                <a href="/delete/{index}" class="delete">Delete</a>
            </div>
        </div>
        """

    if not items:
        items = """
        <div class="empty">
            <div style="font-size:45px">💸</div>
            <h3>No expenses yet!</h3>
            <p>Add your first expense to get started.</p>
        </div>
        """

    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>My Expense Tracker</title>
        <meta name="viewport" content="width=device-width, initial-scale=1.0">

        <style>
            * {{
                margin: 0;
                padding: 0;
                box-sizing: border-box;
            }}

            body {{
                font-family: 'Segoe UI', Arial, sans-serif;
                background: #f4f5fb;
                color: #24243b;
            }}

            .container {{
                max-width: 1100px;
                margin: auto;
                padding: 35px 22px;
            }}

            header {{
                display: flex;
                justify-content: space-between;
                align-items: center;
                margin-bottom: 35px;
                flex-wrap: wrap;
                gap: 15px;
            }}

            .logo {{
                font-size: 25px;
                font-weight: 800;
                color: #6546d9;
            }}

            .profile {{
                background: white;
                padding: 10px 18px;
                border-radius: 30px;
                color: #6546d9;
                font-weight: 600;
            }}

            .hero {{
                background: linear-gradient(120deg, #6546d9, #9875f5);
                color: white;
                padding: 38px;
                border-radius: 25px;
                margin-bottom: 28px;
                box-shadow: 0 12px 30px #6546d933;
            }}

            .hero p {{
                opacity: .85;
                margin-bottom: 12px;
            }}

            .hero h1 {{
                font-size: 34px;
                margin-bottom: 12px;
            }}

            .hero h2 {{
                font-size: 38px;
            }}

            .stats {{
                display: grid;
                grid-template-columns: repeat(2, 1fr);
                gap: 20px;
                margin-bottom: 28px;
            }}

            .stat-card {{
                background: white;
                padding: 25px;
                border-radius: 20px;
                box-shadow: 0 5px 20px #2020500a;
            }}

            .stat-card p {{
                color: #85859b;
                margin-bottom: 12px;
            }}

            .stat-card h2 {{
                font-size: 27px;
            }}

            .content {{
                display: grid;
                grid-template-columns: 1fr 1.2fr;
                gap: 25px;
            }}

            .card {{
                background: white;
                padding: 28px;
                border-radius: 22px;
                box-shadow: 0 5px 20px #2020500a;
            }}

            .card h2 {{
                margin-bottom: 22px;
                font-size: 21px;
            }}

            label {{
                display: block;
                margin: 15px 0 8px;
                font-weight: 600;
                font-size: 14px;
            }}

            input, select {{
                width: 100%;
                padding: 14px;
                border: 1px solid #e4e3ef;
                border-radius: 12px;
                outline: none;
                font-size: 15px;
                background: #fafaff;
            }}

            input:focus, select:focus {{
                border-color: #7656e8;
            }}

            button {{
                width: 100%;
                margin-top: 22px;
                padding: 15px;
                background: #6546d9;
                color: white;
                border: none;
                border-radius: 12px;
                font-size: 16px;
                font-weight: 700;
                cursor: pointer;
                transition: .2s;
            }}

            button:hover {{
                background: #5032bd;
                transform: translateY(-2px);
            }}

            .transaction {{
                display: flex;
                justify-content: space-between;
                align-items: center;
                padding: 16px 0;
                border-bottom: 1px solid #eeeeF5;
                gap: 10px;
            }}

            .transaction-left {{
                display: flex;
                align-items: center;
                gap: 13px;
                min-width: 0;
            }}

            .transaction-icon {{
                background: #f0edff;
                width: 45px;
                height: 45px;
                border-radius: 14px;
                display: grid;
                place-items: center;
                font-size: 21px;
                flex-shrink: 0;
            }}

            .transaction h3 {{
                font-size: 15px;
                overflow-wrap: anywhere;
            }}

            .transaction p {{
                color: #9292a5;
                font-size: 13px;
                margin-top: 5px;
            }}

            .transaction-right {{
                text-align: right;
                flex-shrink: 0;
            }}

            .transaction-right strong {{
                display: block;
                font-size: 15px;
            }}

            .delete {{
                display: inline-block;
                color: #e05268;
                font-size: 12px;
                text-decoration: none;
                margin-top: 6px;
            }}

            .empty {{
                text-align: center;
                padding: 35px 10px;
                color: #9292a5;
            }}

            .empty h3 {{
                color: #44445c;
                margin: 12px 0 8px;
            }}

            footer {{
                text-align: center;
                margin-top: 35px;
                color: #9999aa;
                font-size: 13px;
            }}

            @media(max-width: 750px) {{
                .content {{
                    grid-template-columns: 1fr;
                }}

                .hero {{
                    padding: 28px 22px;
                }}

                .hero h1 {{
                    font-size: 26px;
                }}

                .hero h2 {{
                    font-size: 30px;
                }}

                .stats {{
                    gap: 12px;
                }}

                .stat-card {{
                    padding: 18px;
                }}

                .stat-card h2 {{
                    font-size: 21px;
                }}

                .container {{
                    padding: 22px 14px;
                }}
            }}
        </style>
    </head>

    <body>
        <div class="container">

            <header>
                <div class="logo">✦ SpendSmart</div>
                <div class="profile">👤 My Dashboard</div>
            </header>

            <section class="hero">
                <p>YOUR PERSONAL FINANCE DASHBOARD</p>
                <h1>Welcome back! 👋</h1>
                <p>Track your spending. Take control of your money.</p>
                <p style="margin-top:22px">TOTAL EXPENSES</p>
                <h2>₹{total:,.2f}</h2>
            </section>

            <section class="stats">
                <div class="stat-card">
                    <p>💰 Total Spending</p>
                    <h2>₹{total:,.2f}</h2>
                </div>

                <div class="stat-card">
                    <p>🧾 Transactions</p>
                    <h2>{count}</h2>
                </div>
            </section>

            <section class="content">

                <div class="card">
                    <h2>➕ Add New Expense</h2>

                    <form method="post">

                        <label>Expense Name</label>
                        <input name="name"
                               placeholder="e.g. Lunch, Shopping"
                               maxlength="100"
                               required>

                        <label>Amount (₹)</label>
                        <input name="amount"
                               type="number"
                               step="0.01"
                               min="0.01"
                               placeholder="Enter amount"
                               required>

                        <label>Category</label>
                        <select name="category">
                            <option>Food</option>
                            <option>Travel</option>
                            <option>Shopping</option>
                            <option>Bills</option>
                            <option>Education</option>
                            <option>Other</option>
                        </select>

                        <button type="submit">+ Add Expense</button>
                    </form>
                </div>

                <div class="card">
                    <h2>📋 Recent Transactions</h2>
                    {items}
                </div>

            </section>

            <footer>
                SpendSmart © 2026 · Manage money, live better ✨
            </footer>

        </div>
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
