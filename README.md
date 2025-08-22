# Invoices Dashboard — Codespaces Starter

This is a ready-to-run starter for the internship assignment using **Python (FastAPI + Streamlit) + Postgres** on **GitHub Codespaces**.

## Quick Start (Codespaces)

1. Create a **new GitHub repository** and upload this project (or use *Add file → Upload files*).
2. Click **Code → Create codespace on main**.
3. Wait for the container to build (it installs Python deps and starts a Postgres sidecar).
4. Open a terminal in Codespaces and run:
   ```bash
   uvicorn app.main:app --host 0.0.0.0 --port 8000
   ```
   - Open the forwarded **FastAPI** port when prompted.
5. Open a **new terminal** and run the UI:
   ```bash
   streamlit run ui_app.py --server.port 8501 --server.address 0.0.0.0
   ```
   - Open the forwarded **Streamlit** port when prompted.

> The database is pre-seeded via `scripts/sql/init.sql`. Connection string is in `.env`.

## Endpoints

- `GET /invoices` — list invoices with amount, total_paid, outstanding, aging bucket
- `POST /payments` — record a payment (partial allowed)
- `GET /kpis` — totals and % overdue
- `GET /top-customers` — top 5 by outstanding

## Tests
Run unit tests for aging bucket:
```bash
pytest -q
```

## Screenshots to include
- Dashboard view (KPIs + table + chart)
- Filters in action
- Record Payment form
- After saving a payment
