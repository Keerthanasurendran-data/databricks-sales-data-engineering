# Databricks notebook source
# MAGIC %sql
# MAGIC SELECT 'Staging' AS Layer, COUNT(*) AS RowCount
# MAGIC FROM workspace.sales_staging.orders_source
# MAGIC
# MAGIC UNION ALL
# MAGIC
# MAGIC SELECT 'Bronze', COUNT(*)
# MAGIC FROM workspace.sales_bronze.orders
# MAGIC
# MAGIC UNION ALL
# MAGIC
# MAGIC SELECT 'Silver', COUNT(*)
# MAGIC FROM workspace.sales_silver.orders_clean
# MAGIC
# MAGIC UNION ALL
# MAGIC
# MAGIC SELECT 'Fact Sales', COUNT(*)
# MAGIC FROM workspace.sales_gold.fact_sales;

# COMMAND ----------

