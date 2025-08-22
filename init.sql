-- Schema
CREATE TABLE IF NOT EXISTS customers (
  customer_id SERIAL PRIMARY KEY,
  name TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS invoices (
  invoice_id SERIAL PRIMARY KEY,
  customer_id INT NOT NULL REFERENCES customers(customer_id),
  invoice_date DATE NOT NULL,
  due_date DATE NOT NULL,
  amount NUMERIC(12,2) NOT NULL CHECK (amount >= 0)
);

CREATE TABLE IF NOT EXISTS payments (
  payment_id SERIAL PRIMARY KEY,
  invoice_id INT NOT NULL REFERENCES invoices(invoice_id),
  payment_date DATE NOT NULL,
  amount NUMERIC(12,2) NOT NULL CHECK (amount > 0)
);

-- Seed
INSERT INTO customers (name) VALUES
('Acme') ON CONFLICT DO NOTHING;
INSERT INTO customers (name) VALUES
('Globex'),('Soylent'),('Initech'),('Umbrella')
ON CONFLICT DO NOTHING;

INSERT INTO invoices (customer_id, invoice_date, due_date, amount) VALUES
 (1,'2025-06-01','2025-06-15', 1200.00),
 (1,'2025-06-20','2025-07-05',  800.00),
 (2,'2025-07-01','2025-07-15', 2500.00),
 (3,'2025-07-10','2025-07-25',  600.00),
 (4,'2025-08-01','2025-08-10', 1700.00)
 ON CONFLICT DO NOTHING;

INSERT INTO payments (invoice_id, payment_date, amount) VALUES
 (1,'2025-06-10',400.00),
 (3,'2025-07-12',500.00);
