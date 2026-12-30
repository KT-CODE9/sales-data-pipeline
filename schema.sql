CREATE DATABASE IF NOT EXISTS sales_db;
USE sales_db;
CREATE TABLE IF NOT EXISTS sales (
  order_id INT PRIMARY KEY,
  customer VARCHAR(100),
  amount DECIMAL(10,2),
  status VARCHAR(20)
);