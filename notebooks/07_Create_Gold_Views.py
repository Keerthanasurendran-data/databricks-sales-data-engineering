# Databricks notebook source
# MAGIC %md
# MAGIC # 07_Create_Gold_Views
# MAGIC
# MAGIC **Purpose:** Create reporting views for business users.
# MAGIC
# MAGIC **Source:** workspace.sales_gold.fact_sales
# MAGIC
# MAGIC **Target:** Gold Views
# MAGIC
# MAGIC **Output:** Analytics-ready views.

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE OR REPLACE VIEW workspace.sales_gold.vw_sales_by_category
# MAGIC AS
# MAGIC SELECT
# MAGIC     product.ProductCategory,
# MAGIC     SUM(fact.Quantity) AS TotalQuantity,
# MAGIC     ROUND(SUM(fact.TotalAmount), 2) AS TotalRevenue
# MAGIC FROM workspace.sales_gold.fact_sales fact
# MAGIC INNER JOIN workspace.sales_gold.dim_product product
# MAGIC     ON fact.ProductKey = product.ProductKey
# MAGIC GROUP BY product.ProductCategory;

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE OR REPLACE VIEW workspace.sales_gold.vw_monthly_sales
# MAGIC AS
# MAGIC SELECT
# MAGIC     date.Year,
# MAGIC     date.MonthNumber,
# MAGIC     date.MonthName,
# MAGIC     COUNT(DISTINCT fact.OrderID) AS NumberOfOrders,
# MAGIC     SUM(fact.Quantity) AS UnitsSold,
# MAGIC     ROUND(SUM(fact.TotalAmount), 2) AS TotalRevenue
# MAGIC FROM workspace.sales_gold.fact_sales fact
# MAGIC INNER JOIN workspace.sales_gold.dim_date date
# MAGIC     ON fact.DateKey = date.DateKey
# MAGIC GROUP BY
# MAGIC     date.Year,
# MAGIC     date.MonthNumber,
# MAGIC     date.MonthName;

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE OR REPLACE VIEW workspace.sales_gold.vw_monthly_sales
# MAGIC AS
# MAGIC SELECT
# MAGIC     date.Year,
# MAGIC     date.MonthNumber,
# MAGIC     date.MonthName,
# MAGIC     COUNT(DISTINCT fact.OrderID) AS NumberOfOrders,
# MAGIC     SUM(fact.Quantity) AS UnitsSold,
# MAGIC     ROUND(SUM(fact.TotalAmount), 2) AS TotalRevenue
# MAGIC FROM workspace.sales_gold.fact_sales fact
# MAGIC INNER JOIN workspace.sales_gold.dim_date date
# MAGIC     ON fact.DateKey = date.DateKey
# MAGIC GROUP BY
# MAGIC     date.Year,
# MAGIC     date.MonthNumber,
# MAGIC     date.MonthName;

# COMMAND ----------

