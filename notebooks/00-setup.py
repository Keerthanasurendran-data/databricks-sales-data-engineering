# Databricks notebook source
# MAGIC %md
# MAGIC # 00_Setup
# MAGIC
# MAGIC **Purpose:** Create project schemas and staging tables.
# MAGIC
# MAGIC **Source:** None
# MAGIC
# MAGIC **Target:** workspace.sales_staging
# MAGIC
# MAGIC **Output:** Project environment ready for data ingestion.

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE SCHEMA IF NOT EXISTS workspace.sales_staging;
# MAGIC CREATE SCHEMA IF NOT EXISTS workspace.sales_bronze;
# MAGIC CREATE SCHEMA IF NOT EXISTS workspace.sales_silver;
# MAGIC CREATE SCHEMA IF NOT EXISTS workspace.sales_gold;
# MAGIC

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE TABLE IF NOT EXISTS workspace.sales_staging.orders_source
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
# MAGIC     Country STRING
# MAGIC )
# MAGIC USING DELTA;

# COMMAND ----------

