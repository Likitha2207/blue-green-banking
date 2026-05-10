from flask import Flask, jsonify
import os
import socket
from datetime import datetime

app = Flask(__name__)

# ─── Configuration ────────────────────────────────────────────────────────────
APP_VERSION = "v2"
APP_COLOR   = "green"
APP_NAME    = "SecureBank API"

# ─── Routes ───────────────────────────────────────────────────────────────────

@app.route("/")
def home():
    """
    Updated home endpoint.
    v2 adds timestamp and improved response format.
    """
    return jsonify({
        "app":        APP_NAME,
        "version":    APP_VERSION,
        "environment": APP_COLOR,
        "message":    "Welcome to SecureBank! This is the NEW & IMPROVED version.",
        "pod_name":   socket.gethostname(),
        "status":     "healthy",
        "timestamp":  datetime.utcnow().isoformat(),  # NEW in v2
        "api_docs":   "/docs"                          # NEW in v2
    })

@app.route("/health")
def health():
    """
    Enhanced health check.
    v2 includes additional system info.
    """
    return jsonify({
        "status":    "healthy",
        "version":   APP_VERSION,
        "timestamp": datetime.utcnow().isoformat(),
        "uptime":    "check /metrics for details"
    }), 200

@app.route("/account/<account_id>")
def get_account(account_id):
    """
    Enhanced account endpoint.
    v2 adds credit score and last_login fields.
    """
    mock_accounts = {
        "ACC001": {
            "name":        "John Doe",
            "balance":     15000.00,
            "currency":    "USD",
            "credit_score": 780,       # NEW in v2
            "last_login":  "2024-01-15" # NEW in v2
        },
        "ACC002": {
            "name":        "Jane Smith",
            "balance":     32500.50,
            "currency":    "USD",
            "credit_score": 820,
            "last_login":  "2024-01-16"
        },
    }

    account = mock_accounts.get(account_id)
    if account:
        return jsonify({
            "account_id":  account_id,
            "data":        account,
            "served_by":   f"SecureBank {APP_VERSION} ({APP_COLOR})",
            "response_time_ms": 12    # NEW in v2: performance metrics
        })

    return jsonify({"error": "Account not found", "code": "ACC_NOT_FOUND"}), 404

@app.route("/transaction", methods=["GET"])
def transaction_info():
    """
    Upgraded transaction endpoint.
    v2 supports new payment methods.
    """
    return jsonify({
        "version":            APP_VERSION,
        "transaction_format": "modern",    # Changed from 'legacy'
        "features": [
            "basic_transfer",
            "balance_check",
            "instant_payment",             # NEW in v2
            "international_wire",          # NEW in v2
            "crypto_gateway"               # NEW in v2
        ],
        "message": "v2 transaction system - faster and feature-rich"
    })

@app.route("/metrics")
def metrics():
    """
    NEW endpoint in v2 - provides system metrics.
    This is a feature that v1 doesn't have.
    """
    return jsonify({
        "version":        APP_VERSION,
        "requests_served": 1024,
        "average_response_ms": 15,
        "uptime_hours":   72
    })

# ─── Entry Point ──────────────────────────────────────────────────────────────

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    print(f"🟢 Starting {APP_NAME} {APP_VERSION} (GREEN) on port {port}")
    app.run(host="0.0.0.0", port=port, debug=False)