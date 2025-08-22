from datetime import date

def compute_aging_bucket(due_date: date, today: date, outstanding: float) -> str:
    if outstanding <= 0:
        return "Paid"
    if due_date >= today:
        return "Current"
    days = (today - due_date).days
    if 1 <= days <= 30:   return "0–30"
    if 31 <= days <= 60:  return "31–60"
    if 61 <= days <= 90:  return "61–90"
    return "90+"
