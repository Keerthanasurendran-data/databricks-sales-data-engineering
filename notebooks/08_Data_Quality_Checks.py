# Databricks notebook source
# MAGIC %md
# MAGIC # 08_Data_Quality_Checks
# MAGIC
# MAGIC **Purpose:** Validate the data warehouse.
# MAGIC
# MAGIC **Checks:**
# MAGIC - Duplicate records
# MAGIC - Missing keys
# MAGIC - Invalid values
# MAGIC
# MAGIC **Output:** Data quality validation results.

# COMMAND ----------

# MAGIC %sql
# MAGIC -- Duplicate order check
# MAGIC SELECT
# MAGIC     OrderID,
# MAGIC     COUNT(*) AS DuplicateCount
# MAGIC FROM workspace.sales_gold.fact_sales
# MAGIC GROUP BY OrderID
# MAGIC HAVING COUNT(*) > 1;

# COMMAND ----------

# MAGIC %sql
# MAGIC -- Missing dimension keys
# MAGIC SELECT *
# MAGIC FROM workspace.sales_gold.fact_sales
# MAGIC WHERE CustomerKey IS NULL
# MAGIC    OR ProductKey IS NULL
# MAGIC    OR DateKey IS NULL;

# COMMAND ----------

# MAGIC %sql
# MAGIC -- Invalid sales amounts
# MAGIC SELECT *
# MAGIC FROM workspace.sales_gold.fact_sales
# MAGIC WHERE Quantity <= 0
# MAGIC    OR UnitPrice < 0
# MAGIC    OR TotalAmount < 0;

# COMMAND ----------

# MAGIC %sql
# MAGIC -- More than one current customer version
# MAGIC SELECT
# MAGIC     CustomerID,
# MAGIC     COUNT(*) AS CurrentVersionCount
# MAGIC FROM workspace.sales_gold.dim_customer
# MAGIC WHERE IsCurrent = true
# MAGIC GROUP BY CustomerID
# MAGIC HAVING COUNT(*) > 1;

# COMMAND ----------

