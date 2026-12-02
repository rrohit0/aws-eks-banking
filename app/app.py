
import os
from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "application": "Banking API",
        "project": "AWS EKS Infrastructure & CI/CD",
        "environment": os.getenv("APP_ENV", "development"),
        "status": "running"
    })

@app.route("/health")
def health():
    return jsonify({
        "status": "healthy"
    }), 200

@app.route("/api/accounts")
def accounts():
    return jsonify([
        {
            "account_id": 1001,
            "account_type": "Savings",
            "balance": 50000
        },
        {
            "account_id": 1002,
            "account_type": "Current",
            "balance": 75000
        }
    ])

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
