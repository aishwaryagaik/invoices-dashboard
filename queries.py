# Parameterized SQL texts for Postgres
INVOICE_LISTING = '''
WITH pay AS (
  SELECT invoice_id, COALESCE(SUM(amount),0) AS total_paid
  FROM payments GROUP BY invoice_id
)
SELECT
  i.invoice_id, c.name AS customer_name, i.invoice_date, i.due_date,
  i.amount,
  COALESCE(pay.total_paid,0) AS total_paid,
  (i.amount - COALESCE(pay.total_paid,0)) AS outstanding,
  CASE
    WHEN (i.amount - COALESCE(pay.total_paid,0)) <= 0 THEN 'Paid'
    WHEN i.due_date >= :today THEN 'Current'
    WHEN (:today - i.due_date) BETWEEN 1 AND 30 THEN '0–30'
    WHEN (:today - i.due_date) BETWEEN 31 AND 60 THEN '31–60'
    WHEN (:today - i.due_date) BETWEEN 61 AND 90 THEN '61–90'
    ELSE '90+'
  END AS aging_bucket
FROM invoices i
JOIN customers c ON c.customer_id = i.customer_id
LEFT JOIN pay ON pay.invoice_id = i.invoice_id
WHERE (:customer_id IS NULL OR i.customer_id = :customer_id)
  AND (:start_date IS NULL OR i.invoice_date >= :start_date)
  AND (:end_date   IS NULL OR i.invoice_date <= :end_date)
ORDER BY i.due_date DESC;
'''

ADD_PAYMENT = '''
INSERT INTO payments (invoice_id, payment_date, amount)
VALUES (:invoice_id, :payment_date, :amount);
'''

TOP5_CUSTOMERS = '''
WITH pay AS (
  SELECT invoice_id, COALESCE(SUM(amount),0) AS total_paid
  FROM payments GROUP BY invoice_id
)
SELECT c.customer_id, c.name,
       SUM(i.amount - COALESCE(pay.total_paid,0)) AS total_outstanding
FROM invoices i
JOIN customers c ON c.customer_id = i.customer_id
LEFT JOIN pay ON pay.invoice_id = i.invoice_id
GROUP BY c.customer_id, c.name
HAVING SUM(i.amount - COALESCE(pay.total_paid,0)) > 0
ORDER BY total_outstanding DESC
LIMIT 5;
'''

KPIS = '''
WITH sums AS (
  SELECT
    SUM(i.amount)                                   AS total_invoiced,
    COALESCE(SUM(p.amount),0)                       AS total_received,
    SUM(i.amount) - COALESCE(SUM(p.amount),0)       AS total_outstanding
  FROM invoices i
  LEFT JOIN payments p ON p.invoice_id = i.invoice_id
  WHERE (:customer_id IS NULL OR i.customer_id = :customer_id)
    AND (:start_date IS NULL OR i.invoice_date >= :start_date)
    AND (:end_date   IS NULL OR i.invoice_date <= :end_date)
),
overdue AS (
  SELECT
    SUM(i.amount - COALESCE(ps.total_paid,0)) AS overdue_outstanding
  FROM invoices i
  LEFT JOIN (
    SELECT invoice_id, COALESCE(SUM(amount),0) AS total_paid
    FROM payments GROUP BY invoice_id
  ) ps ON ps.invoice_id = i.invoice_id
  WHERE (i.amount - COALESCE(ps.total_paid,0)) > 0 AND i.due_date < :today
    AND (:customer_id IS NULL OR i.customer_id = :customer_id)
    AND (:start_date IS NULL OR i.invoice_date >= :start_date)
    AND (:end_date   IS NULL OR i.invoice_date <= :end_date)
)
SELECT
  s.total_invoiced, s.total_received, s.total_outstanding,
  CASE WHEN s.total_outstanding > 0
       THEN (over.overdue_outstanding / s.total_outstanding) * 100
       ELSE 0 END AS pct_overdue
FROM sums s CROSS JOIN overdue over;
'''
