from datetime import date, timedelta
from app.utils import compute_aging_bucket

def test_paid():
    assert compute_aging_bucket(date(2025,8,1), date(2025,8,22), 0) == "Paid"

def test_current():
    assert compute_aging_bucket(date(2025,8,30), date(2025,8,22), 100) == "Current"

def test_buckets():
    today = date(2025,8,22)
    assert compute_aging_bucket(today - timedelta(days=5), today, 50) == "0–30"
    assert compute_aging_bucket(today - timedelta(days=45), today, 50) == "31–60"
    assert compute_aging_bucket(today - timedelta(days=75), today, 50) == "61–90"
    assert compute_aging_bucket(today - timedelta(days=120), today, 50) == "90+"
