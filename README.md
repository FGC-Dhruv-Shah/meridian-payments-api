# Meridian Pay — Payments API

A minimal, secure payments-ledger service for the Meridian Pay platform. It
exposes read access to payments and accounts over a small HTTP API.

## Design principles

- **Parameterized data access** — SQL is never built from user input; all
  queries in `db.py` use bound parameters.
- **Typed route boundaries** — request inputs are typed and validated before
  reaching business logic.
- **Reviewed on every change** — pull requests are analyzed by **CodeSherlock**,
  which maps findings to **CWE** identifiers and the **OWASP Top 10**.

## Endpoints

| Method | Path | Description |
| ------ | ---- | ----------- |
| `GET`  | `/health` | Service liveness check |
| `GET`  | `/payments/<payment_id>` | Fetch a single payment by id |
| `GET`  | `/accounts/<account_id>/payments` | List recent payments for an account |

## Project layout

```
meridian-payments-api/
├─ app.py     # Flask application and routes
├─ db.py      # parameterized SQLite data-access helpers
└─ README.md
```

## Running locally

```bash
pip install flask
python app.py
# API available at http://127.0.0.1:8000
```

## License

Proprietary — © 2026 Meridian Pay. All rights reserved.
