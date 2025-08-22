import streamlit as st, requests
import pandas as pd
from datetime import date
import matplotlib.pyplot as plt

API = "http://localhost:8000"

st.set_page_config(page_title="Invoices Dashboard", layout="wide")
st.title("Invoices Dashboard")

# Filters
start_default = date(2025,1,1)
start, end = st.date_input("Invoice date range", value=(start_default, date.today()))
customer_id = st.number_input("Customer ID (optional)", min_value=0, value=0, step=1)
cid = None if customer_id == 0 else int(customer_id)

# KPIs
kpi = requests.get(f"{API}/kpis", params={
    "customer_id": cid, "start_date": start, "end_date": end, "today": str(date.today())
}).json() or {"total_invoiced":0,"total_received":0,"total_outstanding":0,"pct_overdue":0}
col1,col2,col3,col4 = st.columns(4)
col1.metric("Total Invoiced", f"{kpi.get('total_invoiced',0):.2f}")
col2.metric("Total Received", f"{kpi.get('total_received',0):.2f}")
col3.metric("Total Outstanding", f"{kpi.get('total_outstanding',0):.2f}")
col4.metric("% Overdue", f"{kpi.get('pct_overdue',0):.1f}%")

# Table
invoices = requests.get(f"{API}/invoices", params={
    "customer_id": cid, "start_date": start, "end_date": end, "today": str(date.today())
}).json()
df = pd.DataFrame(invoices)
st.subheader("Invoices")
if not df.empty:
    def _style_overdue(row):
        try:
            due = pd.to_datetime(row["due_date"]).date()
            if row.get("outstanding", 0) > 0 and due < date.today():
                return ['background-color: #ffe6e6']*len(row)
        except Exception:
            pass
        return ['']*len(row)
    st.dataframe(df.style.apply(_style_overdue, axis=1), use_container_width=True)
else:
    st.info("No invoices found for selected filters.")

# Record Payment
st.subheader("Record Payment")
with st.form("pay"):
    inv_id = st.number_input("Invoice ID", min_value=1, step=1)
    pay_amount = st.number_input("Amount", min_value=0.01, step=0.01, format="%.2f")
    pay_date = st.date_input("Payment Date", value=date.today())
    submitted = st.form_submit_button("Save")
    if submitted:
        r = requests.post(f"{API}/payments", params={
            "invoice_id": int(inv_id),
            "amount": float(pay_amount),
            "payment_date": str(pay_date)
        })
        if r.ok:
            st.success("Payment recorded.")
        else:
            st.error(f"Failed: {r.text}")

# Chart: Top 5 outstanding
st.subheader("Top 5 Customers by Outstanding")
top5 = requests.get(f"{API}/top-customers").json()
if top5:
    tdf = pd.DataFrame(top5)
    fig, ax = plt.subplots()
    ax.bar(tdf["name"], tdf["total_outstanding"])
    ax.set_ylabel("Outstanding")
    ax.set_xlabel("Customer")
    ax.set_title("Top 5 by Outstanding")
    st.pyplot(fig)
else:
    st.caption("No outstanding data yet.")
