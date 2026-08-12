CREATE DATABASE IF NOT EXISTS business_insight_360;
USE business_insight_360;

CREATE TABLE dim_product (
    product_id INT PRIMARY KEY,
    product_name VARCHAR(100),
    category VARCHAR(50)
);

CREATE TABLE dim_customer (
    customer_id INT PRIMARY KEY,
    region VARCHAR(30),
    segment VARCHAR(50)
);

CREATE TABLE fact_sales (
    sale_id BIGINT PRIMARY KEY,
    sale_date DATETIME,
    customer_id INT,
    product_id INT,
    quantity INT,
    unit_price DECIMAL(12,2),
    discount DECIMAL(8,4),
    gross_sales DECIMAL(14,2),
    net_sales DECIMAL(14,2),
    cost DECIMAL(14,2),
    gross_profit DECIMAL(14,2),
    INDEX idx_sales_date (sale_date),
    INDEX idx_sales_customer (customer_id),
    INDEX idx_sales_product (product_id)
);
