from fastapi import FastAPI, Depends
from sqlalchemy import text
from sqlalchemy.orm import Session
from datetime import date
from typing import Optional, List, Dict, Any
from .db import SessionLocal
from .queries import INVOICE_LISTING, ADD_PAYMENT, TOP5_CUSTOMERS, KPIS

app = FastAPI(title="Invoices Dashboard")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/invoices")
def list_invoices(customer_id: Optional[int]=None,
                  start_date: Optional[date]=None,
                  end_date: Optional[date]=None,
                  today: date = date.today(),
                  db: Session = Depends(get_db)) -> List[Dict[str, Any]]:
    rows = db.execute(text(INVOICE_LISTING), {
        "customer_id": customer_id,
        "start_date": start_date,
        "end_date": end_date,
        "today": today
    }).mappings().all()
    return list(rows)

@app.post("/payments")
def add_payment(invoice_id: int, payment_date: date, amount: float,
                db: Session = Depends(get_db)):
    db.execute(text(ADD_PAYMENT), {
        "invoice_id": invoice_id,
        "payment_date": payment_date,
        "amount": amount
    })
    db.commit()
    return {"status": "ok"}

@app.get("/kpis")
def kpis(customer_id: Optional[int]=None,
         start_date: Optional[date]=None,
         end_date: Optional[date]=None,
         today: date = date.today(),
         db: Session = Depends(get_db)):
    row = db.execute(text(KPIS), {
        "customer_id": customer_id,
        "start_date": start_date,
        "end_date": end_date,
        "today": today
    }).mappings().first()
    return row or {}

@app.get("/top-customers")
def top_customers(db: Session = Depends(get_db)):
    return list(db.execute(text(TOP5_CUSTOMERS)).mappings().all())
