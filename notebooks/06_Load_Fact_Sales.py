# Databricks notebook source
# MAGIC %md
# MAGIC # 06_Load_Fact_Sales
# MAGIC
# MAGIC **Purpose:** Load the Sales Fact table.
# MAGIC
# MAGIC **Source:** Silver orders and Gold dimensions.
# MAGIC
# MAGIC **Target:** workspace.sales_gold.fact_sales
# MAGIC
# MAGIC **Output:** Business-ready fact table.

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE OR REPLACE TABLE workspace.sales_gold.dim_date
# MAGIC USING DELTA
# MAGIC AS
# MAGIC SELECT DISTINCT
# MAGIC     CAST(date_format(OrderDate, 'yyyyMMdd') AS INT) AS DateKey,
# MAGIC     OrderDate AS FullDate,
# MAGIC     year(OrderDate) AS Year,
# MAGIC     quarter(OrderDate) AS Quarter,
# MAGIC     month(OrderDate) AS MonthNumber,
# MAGIC     date_format(OrderDate, 'MMMM') AS MonthName,
# MAGIC     day(OrderDate) AS DayOfMonth,
# MAGIC     date_format(OrderDate, 'EEEE') AS DayName
# MAGIC FROM workspace.sales_silver.orders_clean;

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE TABLE IF NOT EXISTS workspace.sales_gold.fact_sales
# MAGIC (
# MAGIC     OrderID INT,
# MAGIC     DateKey INT,
# MAGIC     CustomerKey BIGINT,
# MAGIC     ProductKey BIGINT,
# MAGIC     Quantity INT,
# MAGIC     UnitPrice DECIMAL(10,2),
# MAGIC     TotalAmount DECIMAL(12,2),
# MAGIC     LoadedAt TIMESTAMP
# MAGIC )
# MAGIC USING DELTA;

# COMMAND ----------

# MAGIC %sql
# MAGIC MERGE INTO workspace.sales_gold.fact_sales AS target
# MAGIC USING
# MAGIC (
# MAGIC     SELECT
# MAGIC         orders.OrderID,
# MAGIC         CAST(date_format(orders.OrderDate, 'yyyyMMdd') AS INT) AS DateKey,
# MAGIC         customer.CustomerKey,
# MAGIC         product.ProductKey,
# MAGIC         orders.Quantity,
# MAGIC         orders.UnitPrice,
# MAGIC         orders.TotalAmount,
# MAGIC         current_timestamp() AS LoadedAt
# MAGIC     FROM workspace.sales_silver.orders_clean orders
# MAGIC
# MAGIC     INNER JOIN workspace.sales_gold.dim_customer customer
# MAGIC         ON orders.CustomerID = customer.CustomerID
# MAGIC        AND customer.IsCurrent = true
# MAGIC
# MAGIC     INNER JOIN workspace.sales_gold.dim_product product
# MAGIC         ON orders.ProductID = product.ProductID
# MAGIC ) AS source
# MAGIC
# MAGIC ON target.OrderID = source.OrderID
# MAGIC
# MAGIC WHEN MATCHED THEN UPDATE SET
# MAGIC     target.DateKey = source.DateKey,
# MAGIC     target.CustomerKey = source.CustomerKey,
# MAGIC     target.ProductKey = source.ProductKey,
# MAGIC     target.Quantity = source.Quantity,
# MAGIC     target.UnitPrice = source.UnitPrice,
# MAGIC     target.TotalAmount = source.TotalAmount,
# MAGIC     target.LoadedAt = source.LoadedAt
# MAGIC
# MAGIC WHEN NOT MATCHED THEN
# MAGIC INSERT
# MAGIC (
# MAGIC     OrderID,
# MAGIC     DateKey,
# MAGIC     CustomerKey,
# MAGIC     ProductKey,
# MAGIC     Quantity,
# MAGIC     UnitPrice,
# MAGIC     TotalAmount,
# MAGIC     LoadedAt
# MAGIC )
# MAGIC VALUES
# MAGIC (
# MAGIC     source.OrderID,
# MAGIC     source.DateKey,
# MAGIC     source.CustomerKey,
# MAGIC     source.ProductKey,
# MAGIC     source.Quantity,
# MAGIC     source.UnitPrice,
# MAGIC     source.TotalAmount,
# MAGIC     source.LoadedAt
# MAGIC );

# COMMAND ----------

