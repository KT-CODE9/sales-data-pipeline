# Sales Data Pipeline (ETL)

A simple pipeline built with Python, pandas and MySQL.

- **Extract:** read `messy_sales.csv`
- **Transform:** remove duplicates, tidy names and statuses, drop rows without a valid amount
- **Load:** store the clean rows in MySQL

**Result:** 7 raw rows became 4 clean records.

## How to run
With MySQL running, run `sudo mysql < schema.sql`, create a `sales_user` with SELECT, INSERT and DELETE rights on `sales_db`, install `pandas` and `mysql-connector-python`, then run `python pipeline.py`.