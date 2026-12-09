
PRAGMA foreign_keys = ON;

-- 1. Medicine Table
CREATE TABLE IF NOT EXISTS medicine (
    medicine_id INTEGER PRIMARY KEY AUTOINCREMENT,
    medicine_name TEXT NOT NULL UNIQUE,
    category TEXT NOT NULL,
    chronic_care INTEGER NOT NULL DEFAULT 0
        CHECK(chronic_care IN (0, 1))
);

-- 2. Batch Table
CREATE TABLE IF NOT EXISTS batch (
    batch_id INTEGER PRIMARY KEY AUTOINCREMENT,
    medicine_id INTEGER NOT NULL,
    batch_number TEXT NOT NULL UNIQUE,
    expiry_date TEXT NOT NULL,
    stock_quantity INTEGER NOT NULL
        CHECK(stock_quantity >= 0),
    FOREIGN KEY (medicine_id)
        REFERENCES medicine(medicine_id),
    CHECK(date(expiry_date) IS NOT NULL)
);

-- 3. Customer Table
CREATE TABLE IF NOT EXISTS customer (
    customer_id INTEGER PRIMARY KEY AUTOINCREMENT,
    customer_name TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE,
    phone TEXT NOT NULL
);

-- 4. Prescription Table
CREATE TABLE IF NOT EXISTS prescription (
    prescription_id INTEGER PRIMARY KEY AUTOINCREMENT,
    customer_id INTEGER NOT NULL,
    medicine_id INTEGER NOT NULL,
    prescribed_date TEXT NOT NULL,
    refill_interval_days INTEGER NOT NULL
        CHECK(refill_interval_days > 0),
    refills_allowed INTEGER NOT NULL
        CHECK(refills_allowed >= 0),
    refills_used INTEGER NOT NULL DEFAULT 0
        CHECK(refills_used >= 0),
    FOREIGN KEY (customer_id)
        REFERENCES customer(customer_id),
    FOREIGN KEY (medicine_id)
        REFERENCES medicine(medicine_id),
    CHECK(refills_used <= refills_allowed),
    CHECK(date(prescribed_date) IS NOT NULL)
);

-- 5. Orders Table
CREATE TABLE IF NOT EXISTS orders (
    order_id INTEGER PRIMARY KEY AUTOINCREMENT,
    customer_id INTEGER NOT NULL,
    order_date TEXT NOT NULL,
    status TEXT NOT NULL
        CHECK(status IN ('Pending', 'Processing',
                         'Dispatched', 'Delivered', 'Cancelled')),
    FOREIGN KEY (customer_id)
        REFERENCES customer(customer_id),
    CHECK(date(order_date) IS NOT NULL)
);

-- 6. Order Items Table
CREATE TABLE IF NOT EXISTS order_items (
    item_id INTEGER PRIMARY KEY AUTOINCREMENT,
    order_id INTEGER NOT NULL,
    batch_id INTEGER NOT NULL,
    prescription_id INTEGER,
    quantity INTEGER NOT NULL CHECK(quantity > 0),
    unit_price REAL NOT NULL CHECK(unit_price >= 0),
    FOREIGN KEY (order_id) REFERENCES orders(order_id),
    FOREIGN KEY (batch_id) REFERENCES batch(batch_id),
    FOREIGN KEY (prescription_id)
        REFERENCES prescription(prescription_id)
);

-- 7. Holidays Table
CREATE TABLE IF NOT EXISTS holidays (
    holiday_id INTEGER PRIMARY KEY AUTOINCREMENT,
    holiday_date TEXT NOT NULL UNIQUE,
    holiday_name TEXT NOT NULL,
    CHECK(date(holiday_date) IS NOT NULL)
);
