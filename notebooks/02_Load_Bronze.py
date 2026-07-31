# Databricks notebook source
# MAGIC %md
# MAGIC # 02_Load_Bronze
# MAGIC
# MAGIC **Purpose:** Load raw data into the Bronze layer.
# MAGIC
# MAGIC **Source:** workspace.sales_staging.orders_source
# MAGIC
# MAGIC **Target:** workspace.sales_bronze.orders
# MAGIC
# MAGIC **Output:** Historical raw sales records.

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE TABLE IF NOT EXISTS workspace.sales_bronze.orders
# MAGIC (
# MAGIC     OrderID INT,
# MAGIC     OrderDate DATE,
# MAGIC     CustomerID INT,
# MAGIC     CustomerName STRING,
# MAGIC     CustomerEmail STRING,
# MAGIC     CustomerCity STRING,
# MAGIC     ProductID INT,
# MAGIC     ProductName STRING,
# MAGIC     ProductCategory STRING,
# MAGIC     Quantity INT,
# MAGIC     UnitPrice DECIMAL(10,2),
# MAGIC     Country STRING,
# MAGIC     SourceSystem STRING,
# MAGIC     IngestedAt TIMESTAMP,
# MAGIC     RecordHash STRING
# MAGIC )
# MAGIC USING DELTA;

# COMMAND ----------

# MAGIC %sql
# MAGIC MERGE INTO workspace.sales_bronze.orders AS target
# MAGIC USING
# MAGIC (
# MAGIC     SELECT
# MAGIC         OrderID,
# MAGIC         OrderDate,
# MAGIC         CustomerID,
# MAGIC         CustomerName,
# MAGIC         CustomerEmail,
# MAGIC         CustomerCity,
# MAGIC         ProductID,
# MAGIC         ProductName,
# MAGIC         ProductCategory,
# MAGIC         Quantity,
# MAGIC         UnitPrice,
# MAGIC         Country,
# MAGIC         'SampleSalesSystem' AS SourceSystem,
# MAGIC         current_timestamp() AS IngestedAt,
# MAGIC         sha2(
# MAGIC             concat_ws(
# MAGIC                 '||',
# MAGIC                 CAST(OrderID AS STRING),
# MAGIC                 CAST(OrderDate AS STRING),
# MAGIC                 CAST(CustomerID AS STRING),
# MAGIC                 CustomerName,
# MAGIC                 CustomerEmail,
# MAGIC                 CustomerCity,
# MAGIC                 CAST(ProductID AS STRING),
# MAGIC                 ProductName,
# MAGIC                 ProductCategory,
# MAGIC                 CAST(Quantity AS STRING),
# MAGIC                 CAST(UnitPrice AS STRING),
# MAGIC                 Country
# MAGIC             ),
# MAGIC             256
# MAGIC         ) AS RecordHash
# MAGIC     FROM workspace.sales_staging.orders_source
# MAGIC ) AS source
# MAGIC
# MAGIC ON target.OrderID = source.OrderID
# MAGIC
# MAGIC WHEN NOT MATCHED THEN
# MAGIC INSERT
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
# MAGIC     Country,
# MAGIC     SourceSystem,
# MAGIC     IngestedAt,
# MAGIC     RecordHash
# MAGIC )
# MAGIC VALUES
# MAGIC (
# MAGIC     source.OrderID,
# MAGIC     source.OrderDate,
# MAGIC     source.CustomerID,
# MAGIC     source.CustomerName,
# MAGIC     source.CustomerEmail,
# MAGIC     source.CustomerCity,
# MAGIC     source.ProductID,
# MAGIC     source.ProductName,
# MAGIC     source.ProductCategory,
# MAGIC     source.Quantity,
# MAGIC     source.UnitPrice,
# MAGIC     source.Country,
# MAGIC     source.SourceSystem,
# MAGIC     source.IngestedAt,
# MAGIC     source.RecordHash
# MAGIC );

# COMMAND ----------

# MAGIC %sql
# MAGIC SELECT COUNT(*) AS BronzeRowCount
# MAGIC FROM workspace.sales_bronze.orders;

# COMMAND ----------

