from flask import Flask, jsonify
import os
import socket

app = Flask(__name__)

# ─── Configuration ────────────────────────────────────────────────────────────
APP_VERSION = "v1"
APP_COLOR   = "blue"
APP_NAME    = "SecureBank API"

# ─── Routes ───────────────────────────────────────────────────────────────────

@app.route("/")
def home():
    """
    Home endpoint - simulates the bank's main API response.
    Returns version info so we can visually confirm which
    version is serving traffic during blue-green switch.
    """
    return jsonify({
        "app":        APP_NAME,
        "version":    APP_VERSION,
        "environment": APP_COLOR,
        "message":    "Welcome to SecureBank! This is the STABLE version.",
        "pod_name":   socket.gethostname(),   # Shows which Pod is responding
        "status":     "healthy"
    })

@app.route("/health")
def health():
    """
    Health check endpoint.
    Kubernetes uses this to know if the Pod is ready to serve traffic.
    """
    return jsonify({
        "status":  "healthy",
        "version": APP_VERSION
    }), 200

@app.route("/account/<account_id>")
def get_account(account_id):
    """
    Simulated account endpoint - represents a real banking API call.
    """
    # In a real app, this would query a database
    mock_accounts = {
        "ACC001": {"name": "John Doe",   "balance": 15000.00, "currency": "USD"},
        "ACC002": {"name": "Jane Smith", "balance": 32500.50, "currency": "USD"},
    }

    account = mock_accounts.get(account_id)
    if account:
        return jsonify({
            "account_id": account_id,
            "data":       account,
            "served_by":  f"SecureBank {APP_VERSION} ({APP_COLOR})"
        })

    return jsonify({"error": "Account not found"}), 404

@app.route("/transaction", methods=["GET"])
def transaction_info():
    """
    Simulates a transaction endpoint.
    v1 uses the old transaction format.
    """
    return jsonify({
        "version":          APP_VERSION,
        "transaction_format": "legacy",
        "features":         ["basic_transfer", "balance_check"],
        "message":          "v1 transaction system - reliable and stable"
    })

# ─── Entry Point ──────────────────────────────────────────────────────────────

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    print(f"🔵 Starting {APP_NAME} {APP_VERSION} (BLUE) on port {port}")
    app.run(host="0.0.0.0", port=port, debug=False)