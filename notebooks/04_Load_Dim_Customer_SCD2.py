# Databricks notebook source
# MAGIC %md
# MAGIC # 04_Load_Dim_Customer_SCD2
# MAGIC
# MAGIC **Purpose:** Maintain the Customer Dimension using SCD Type 2.
# MAGIC
# MAGIC **Source:** workspace.sales_silver.orders_clean
# MAGIC
# MAGIC **Target:** workspace.sales_gold.dim_customer
# MAGIC
# MAGIC **Output:** Customer history with one current record.

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE TABLE IF NOT EXISTS workspace.sales_gold.dim_customer
# MAGIC (
# MAGIC     CustomerKey BIGINT GENERATED ALWAYS AS IDENTITY,
# MAGIC     CustomerID INT,
# MAGIC     CustomerName STRING,
# MAGIC     CustomerEmail STRING,
# MAGIC     CustomerCity STRING,
# MAGIC     Country STRING,
# MAGIC     EffectiveFrom TIMESTAMP,
# MAGIC     EffectiveTo TIMESTAMP,
# MAGIC     IsCurrent BOOLEAN,
# MAGIC     AttributeHash STRING
# MAGIC )
# MAGIC USING DELTA;

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE OR REPLACE TEMP VIEW latest_customer AS
# MAGIC
# MAGIC SELECT
# MAGIC     CustomerID,
# MAGIC     CustomerName,
# MAGIC     CustomerEmail,
# MAGIC     CustomerCity,
# MAGIC     Country,
# MAGIC
# MAGIC     sha2(
# MAGIC         concat_ws(
# MAGIC             '||',
# MAGIC             CustomerName,
# MAGIC             CustomerEmail,
# MAGIC             CustomerCity,
# MAGIC             Country
# MAGIC         ),
# MAGIC         256
# MAGIC     ) AS AttributeHash
# MAGIC
# MAGIC FROM
# MAGIC (
# MAGIC     SELECT
# MAGIC         CustomerID,
# MAGIC         CustomerName,
# MAGIC         CustomerEmail,
# MAGIC         CustomerCity,
# MAGIC         Country,
# MAGIC         OrderDate,
# MAGIC         IngestedAt,
# MAGIC
# MAGIC         ROW_NUMBER() OVER
# MAGIC         (
# MAGIC             PARTITION BY CustomerID
# MAGIC             ORDER BY OrderDate DESC, IngestedAt DESC
# MAGIC         ) AS RowNumber
# MAGIC
# MAGIC     FROM workspace.sales_silver.orders_clean
# MAGIC )
# MAGIC
# MAGIC WHERE RowNumber = 1;

# COMMAND ----------

# MAGIC %sql
# MAGIC MERGE INTO workspace.sales_gold.dim_customer AS target
# MAGIC
# MAGIC USING latest_customer AS source
# MAGIC
# MAGIC ON target.CustomerID = source.CustomerID
# MAGIC AND target.IsCurrent = true
# MAGIC
# MAGIC WHEN MATCHED
# MAGIC AND target.AttributeHash <> source.AttributeHash
# MAGIC
# MAGIC THEN UPDATE SET
# MAGIC     target.EffectiveTo = current_timestamp(),
# MAGIC     target.IsCurrent = false;

# COMMAND ----------

# MAGIC %sql
# MAGIC INSERT INTO workspace.sales_gold.dim_customer
# MAGIC (
# MAGIC     CustomerID,
# MAGIC     CustomerName,
# MAGIC     CustomerEmail,
# MAGIC     CustomerCity,
# MAGIC     Country,
# MAGIC     EffectiveFrom,
# MAGIC     EffectiveTo,
# MAGIC     IsCurrent,
# MAGIC     AttributeHash
# MAGIC )
# MAGIC
# MAGIC SELECT
# MAGIC     source.CustomerID,
# MAGIC     source.CustomerName,
# MAGIC     source.CustomerEmail,
# MAGIC     source.CustomerCity,
# MAGIC     source.Country,
# MAGIC     current_timestamp() AS EffectiveFrom,
# MAGIC     TIMESTAMP '9999-12-31 23:59:59' AS EffectiveTo,
# MAGIC     true AS IsCurrent,
# MAGIC     source.AttributeHash
# MAGIC
# MAGIC FROM latest_customer AS source
# MAGIC
# MAGIC LEFT JOIN workspace.sales_gold.dim_customer AS target
# MAGIC     ON source.CustomerID = target.CustomerID
# MAGIC    AND target.IsCurrent = true
# MAGIC    AND source.AttributeHash = target.AttributeHash
# MAGIC
# MAGIC WHERE target.CustomerID IS NULL;

# COMMAND ----------

