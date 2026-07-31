# Databricks notebook source
# MAGIC %md
# MAGIC # 01_Load_Staging
# MAGIC
# MAGIC **Purpose:** Load daily sales data into the staging layer.
# MAGIC
# MAGIC **Source:** Sample Sales Data
# MAGIC
# MAGIC **Target:** workspace.sales_staging.orders_source
# MAGIC
# MAGIC **Output:** Raw source data ready for Bronze.

# COMMAND ----------

# MAGIC %sql
# MAGIC TRUNCATE TABLE workspace.sales_staging.orders_source;

# COMMAND ----------

# MAGIC %sql
# MAGIC INSERT INTO workspace.sales_staging.orders_source
# MAGIC (
# MAGIC     OrderID,
# MAGIC     OrderDate,
# MAGIC     CustomerID,
# MAGIC     CustomerName,
# MAGIC     CustomerEmail,
# MAGIC     CustomerCity,
# MAGIC     ProductID,
# MAGIC     ProductName,
# MAGIC     ProductCategory,
# MAGIC     Quantity,
# MAGIC     UnitPrice,
# MAGIC     Country
# MAGIC )
# MAGIC VALUES
# MAGIC (1, '2026-07-01', 101, 'Alice Johnson', 'alice@example.com', 'London',
# MAGIC  201, 'Laptop', 'Electronics', 1, 850.00, 'United Kingdom'),
# MAGIC
# MAGIC (2, '2026-07-01', 102, 'Bob Smith', 'bob@example.com', 'Manchester',
# MAGIC  202, 'Smartphone', 'Electronics', 2, 500.00, 'United Kingdom'),
# MAGIC
# MAGIC (3, '2026-07-02', 103, 'Charlie Brown', 'charlie@example.com', 'Bristol',
# MAGIC  203, 'Office Chair', 'Furniture', 1, 220.00, 'United Kingdom'),
# MAGIC
# MAGIC (4, '2026-07-02', 104, 'Diana Green', 'diana@example.com', 'Exeter',
# MAGIC  204, 'Desk', 'Furniture', 1, 350.00, 'United Kingdom'),
# MAGIC
# MAGIC (5, '2026-07-03', 105, 'Ethan Wilson', 'ethan@example.com', 'Leeds',
# MAGIC  205, 'Headphones', 'Electronics', 3, 90.00, 'United Kingdom'),
# MAGIC
# MAGIC (6, '2026-07-03', 101, 'Alice Johnson', 'alice@example.com', 'London',
# MAGIC  206, 'Keyboard', 'Electronics', 2, 60.00, 'United Kingdom'),
# MAGIC
# MAGIC (7, '2026-07-04', 102, 'Bob Smith', 'bob@example.com', 'Manchester',
# MAGIC  207, 'Mouse', 'Electronics', 2, 35.00, 'United Kingdom'),
# MAGIC
# MAGIC (8, '2026-07-04', 103, 'Charlie Brown', 'charlie@example.com', 'Bristol',
# MAGIC  208, 'Monitor', 'Electronics', 1, 280.00, 'United Kingdom'),
# MAGIC
# MAGIC (9, '2026-07-05', 104, 'Diana Green', 'diana@example.com', 'Exeter',
# MAGIC  209, 'Bookshelf', 'Furniture', 1, 180.00, 'United Kingdom'),
# MAGIC
# MAGIC (10, '2026-07-05', 105, 'Ethan Wilson', 'ethan@example.com', 'Leeds',
# MAGIC  210, 'Webcam', 'Electronics', 2, 75.00, 'United Kingdom');

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT *
# MAGIC FROM workspace.sales_staging.orders_source
# MAGIC ORDER BY OrderID;

# COMMAND ----------

