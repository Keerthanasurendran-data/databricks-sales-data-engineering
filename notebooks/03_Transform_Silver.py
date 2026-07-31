# Databricks notebook source
# MAGIC %md
# MAGIC # 03_Transform_Silver
# MAGIC
# MAGIC **Purpose:** Clean and standardise sales data.
# MAGIC
# MAGIC **Source:** workspace.sales_bronze.orders
# MAGIC
# MAGIC **Target:** workspace.sales_silver.orders_clean
# MAGIC
# MAGIC **Output:** Validated and deduplicated sales records.

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE OR REPLACE TABLE workspace.sales_silver.orders_clean
# MAGIC USING DELTA
# MAGIC AS
# MAGIC WITH cleaned AS
# MAGIC (
# MAGIC     SELECT
# MAGIC         OrderID,
# MAGIC         OrderDate,
# MAGIC         CustomerID,
# MAGIC         initcap(trim(CustomerName)) AS CustomerName,
# MAGIC         lower(trim(CustomerEmail)) AS CustomerEmail,
# MAGIC         initcap(trim(CustomerCity)) AS CustomerCity,
# MAGIC         ProductID,
# MAGIC         initcap(trim(ProductName)) AS ProductName,
# MAGIC         initcap(trim(ProductCategory)) AS ProductCategory,
# MAGIC         Quantity,
# MAGIC         UnitPrice,
# MAGIC         initcap(trim(Country)) AS Country,
# MAGIC         ROUND(Quantity * UnitPrice, 2) AS TotalAmount,
# MAGIC         IngestedAt,
# MAGIC         ROW_NUMBER() OVER
# MAGIC         (
# MAGIC             PARTITION BY OrderID
# MAGIC             ORDER BY IngestedAt DESC
# MAGIC         ) AS RowNumber
# MAGIC     FROM workspace.sales_bronze.orders
# MAGIC     WHERE OrderID IS NOT NULL
# MAGIC       AND CustomerID IS NOT NULL
# MAGIC       AND ProductID IS NOT NULL
# MAGIC       AND Quantity > 0
# MAGIC       AND UnitPrice >= 0
# MAGIC )
# MAGIC SELECT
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
# MAGIC     TotalAmount,
# MAGIC     Country,
# MAGIC     IngestedAt
# MAGIC FROM cleaned
# MAGIC WHERE RowNumber = 1;

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT
# MAGIC     OrderID,
# MAGIC     COUNT(*) AS RecordCount
# MAGIC FROM workspace.sales_silver.orders_clean
# MAGIC GROUP BY OrderID
# MAGIC HAVING COUNT(*) > 1;

# COMMAND ----------

# DBTITLE 1,Cell 3
# MAGIC %sql
# MAGIC SELECT *
# MAGIC FROM workspace.sales_silver.orders_clean

# COMMAND ----------

