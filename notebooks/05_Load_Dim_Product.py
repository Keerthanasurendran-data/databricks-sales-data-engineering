# Databricks notebook source
# MAGIC %md
# MAGIC # 05_Load_Dim_Product
# MAGIC
# MAGIC **Purpose:** Maintain the Product Dimension.
# MAGIC
# MAGIC **Source:** workspace.sales_silver.orders_clean
# MAGIC
# MAGIC **Target:** workspace.sales_gold.dim_product
# MAGIC
# MAGIC **Output:** Current product information.

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE TABLE IF NOT EXISTS workspace.sales_gold.dim_product
# MAGIC (
# MAGIC     ProductKey BIGINT GENERATED ALWAYS AS IDENTITY,
# MAGIC     ProductID INT,
# MAGIC     ProductName STRING,
# MAGIC     ProductCategory STRING,
# MAGIC     UnitPrice DECIMAL(10,2),
# MAGIC     CreatedAt TIMESTAMP,
# MAGIC     UpdatedAt TIMESTAMP
# MAGIC )
# MAGIC USING DELTA;

# COMMAND ----------

# MAGIC %sql
# MAGIC MERGE INTO workspace.sales_gold.dim_product AS target
# MAGIC USING
# MAGIC (
# MAGIC     SELECT DISTINCT
# MAGIC         ProductID,
# MAGIC         ProductName,
# MAGIC         ProductCategory,
# MAGIC         UnitPrice
# MAGIC     FROM workspace.sales_silver.orders_clean
# MAGIC ) AS source
# MAGIC
# MAGIC ON target.ProductID = source.ProductID
# MAGIC
# MAGIC WHEN MATCHED AND
# MAGIC (
# MAGIC        target.ProductName <> source.ProductName
# MAGIC     OR target.ProductCategory <> source.ProductCategory
# MAGIC     OR target.UnitPrice <> source.UnitPrice
# MAGIC )
# MAGIC THEN UPDATE SET
# MAGIC     target.ProductName = source.ProductName,
# MAGIC     target.ProductCategory = source.ProductCategory,
# MAGIC     target.UnitPrice = source.UnitPrice,
# MAGIC     target.UpdatedAt = current_timestamp()
# MAGIC
# MAGIC WHEN NOT MATCHED THEN
# MAGIC INSERT
# MAGIC (
# MAGIC     ProductID,
# MAGIC     ProductName,
# MAGIC     ProductCategory,
# MAGIC     UnitPrice,
# MAGIC     CreatedAt,
# MAGIC     UpdatedAt
# MAGIC )
# MAGIC VALUES
# MAGIC (
# MAGIC     source.ProductID,
# MAGIC     source.ProductName,
# MAGIC     source.ProductCategory,
# MAGIC     source.UnitPrice,
# MAGIC     current_timestamp(),
# MAGIC     current_timestamp()
# MAGIC );

# COMMAND ----------

