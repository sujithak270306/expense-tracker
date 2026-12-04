from flask import Flask, render_template_string, request, redirect
import sqlite3, os

app = Flask(__name__)
DB = "expenses.db"

# Create database table if not exists (only Python, no SQL to learn)
def init_db():
    conn = sqlite3.connect(DB)
    conn.execute("CREATE TABLE IF NOT EXISTS expenses (id INTEGER PRIMARY KEY, item TEXT, amount INTEGER)")
    conn.close()
init_db()

def get_expenses():
    conn = sqlite3.connect(DB)
    cur = conn.cursor()
    cur.execute("SELECT id, item, amount FROM expenses")
    data = cur.fetchall()
    conn.close()
    return data

HTML = """
<!DOCTYPE html>
<html>
<head><meta name="viewport" content="width=device-width, initial-scale=1">
<style>
body{font-family: Segoe UI; background:#f0f2f5; margin:0; padding:20px;}
.card{max-width:500px; margin:30px auto; background:white; padding:25px; border-radius:15px; box-shadow:0 5px 20px rgba(0,0,0,0.1);}
h2{text-align:center;} form{display:flex; gap:10px; margin-bottom:20px;}
input{flex:1; padding:12px; border:1px solid #ddd; border-radius:8px;}
button{padding:12px 20px; background:#4CAF50; color:white; border:none; border-radius:8px; cursor:pointer; font-weight:bold;}
li{background:#fafafa; margin:8px 0; padding:12px 15px; border-radius:8px; display:flex; justify-content:space-between; border-left:4px solid #4CAF50;}
ul{list-style:none; padding:0;}.total{background:#333; color:white; text-align:center; padding:15px; border-radius:10px; margin-top:20px; font-size:20px;}
.delete{color:red; text-decoration:none; background:#ffe6e6; padding:5px 10px; border-radius:5px; font-weight:bold;}
</style>
</head>
<body>
<div class="card">
<h2>
Expense Tracker (DB Version)</h2>
<form method="POST"><input name="item" placeholder="Item" required><input name="amount" type="number" placeholder="₹" required><button>Add</button></form>
<ul>{% for id, item, amount in expenses %}<li><span>{{ item }} - <b>₹{{ amount }}</b></span><a class="delete" href="/delete/{{ id }}">X</a></li>{% else %}<p style="text-align:center;color:#888">No expenses yet</p>{% endfor %}</ul>
<div class="total">Total: ₹{{ total }}</div>
<p style="text-align:center; font-size:12px; color:#888; margin-top:15px">Now using SQLite Database - Internship Ready!</p>
</div>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        conn = sqlite3.connect(DB)
        conn.execute("INSERT INTO expenses (item, amount) VALUES (?,?)", (request.form["item"], int(request.form["amount"])))
        conn.commit()
        conn.close()
        return redirect("/")
    expenses = get_expenses()
    total = sum(e[2] for e in expenses)
    return render_template_string(HTML, expenses=expenses, total=total)

@app.route("/delete/<int:id>")
def delete(id):
    conn = sqlite3.connect(DB)
    conn.execute("DELETE FROM expenses WHERE id=?", (id,))
    conn.commit()
    conn.close()
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)