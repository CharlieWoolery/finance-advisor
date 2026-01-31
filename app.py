from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route("/")
def home():
    return jsonify({"message":"Finance Advisor backend is running!"})

@app.route("/budget", methods=["POST"])
def budget():
    data = request.get_json()
    income = data.get("income", 0)
    expenses = data.get("expenses", {})

    total_expenses = sum(expenses.values())
    savings = income - total_expenses
    savings_rate = round((savings / income) * 100, 2) if income > 0 else 0

    budget_breakdown = {}
    for category, amount in expenses.items():
        budget_breakdown[category] = round((amount / income) * 100, 2) if income > 0 else 0

    return jsonify({
        "total_expenses": total_expenses,
        "savings": savings,
        "savings_rate_percent": savings_rate,
        "budget_breakdown_percent": budget_breakdown
    })

if __name__ == "__main__":
    app.run(debug=True)
    