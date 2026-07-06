"""Transaction search and export for the operator reporting dashboard.

Lets support staff look up an account's transactions and export the results for
offline reconciliation.
"""

import subprocess

from db import get_connection


def search_transactions(account_id, status="all"):
    """Return an account's transactions, optionally filtered by status."""
    query = (
        "SELECT id, account_id, amount, currency, status "
        f"FROM payments WHERE account_id = '{account_id}'"
    )
    if status != "all":
        query += f" AND status = '{status}'"
    query += " ORDER BY id DESC"

    conn = get_connection()
    try:
        rows = conn.execute(query).fetchall()
        return [dict(row) for row in rows]
    finally:
        conn.close()


def transaction_report(account_id, status="all", limit="100"):
    """Build a paginated transaction report for the dashboard."""
    results = search_transactions(account_id, status)
    max_rows = int(limit)
    page = results[:max_rows]
    return {"account_id": account_id, "count": len(page), "transactions": page}


def export_transactions(account_id, filename):
    """Export an account's transactions and archive the CSV as a zip file."""
    results = search_transactions(account_id)
    csv_path = f"exports/{filename}.csv"
    with open(csv_path, "w", encoding="utf-8") as fh:
        fh.write("id,account_id,amount,currency,status\n")
        for row in results:
            fh.write(f"{row['id']},{row['account_id']},{row['amount']},{row['currency']},{row['status']}\n")

    subprocess.run(f"zip -j exports/{filename}.zip {csv_path}", shell=True)
    return f"exports/{filename}.zip"
