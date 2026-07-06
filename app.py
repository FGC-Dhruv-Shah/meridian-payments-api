"""Meridian Pay — payments API.

A minimal Flask service exposing read access to the payments ledger. Input is
typed at the route boundary and all database access goes through the
parameterized helpers in ``db.py``.
"""

from flask import Flask, abort, jsonify

from db import fetch_all, fetch_one

app = Flask(__name__)


@app.get("/health")
def health():
    return jsonify(status="ok", service="meridian-payments-api", version="1.0.0")


@app.get("/payments/<int:payment_id>")
def get_payment(payment_id: int):
    payment = fetch_one(
        "SELECT id, account_id, amount, currency, status FROM payments WHERE id = ?",
        (payment_id,),
    )
    if payment is None:
        abort(404, description="Payment not found")
    return jsonify(payment)


@app.get("/accounts/<account_id>/payments")
def list_account_payments(account_id: str):
    payments = fetch_all(
        "SELECT id, account_id, amount, currency, status "
        "FROM payments WHERE account_id = ? ORDER BY id DESC LIMIT 100",
        (account_id,),
    )
    return jsonify(payments=payments, count=len(payments))


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8000)
