# databricks-sales-data-engineering

## Project Overview

This project demonstrates the design and implementation of an end-to-end Sales Data Warehouse using Databricks and Spark SQL.

The solution follows the Medallion Architecture (Staging → Bronze → Silver → Gold) to ingest, clean and transform raw sales data into a business-ready data warehouse.

The project includes a Customer Slowly Changing Dimension (SCD Type 2), Product and Date Dimensions, a Sales Fact table, Gold reporting views, data quality validation, and an automated Databricks Lakeflow Job workflow.
## Business Scenario

A retail company receives daily sales transaction data from its operational system. The business requires a modern data warehouse to store historical sales data, maintain customer history, and provide reliable datasets for reporting and business analytics.

This project simulates that real-world scenario by implementing a Medallion Architecture in Databricks. The solution ingests raw sales data, transforms it into clean business-ready datasets, and loads a star schema for analytical reporting.
## Solution Architecture

The solution is built using the Medallion Architecture in Databricks. Data flows through four layers:

- **Staging** – Receives the raw sales data.
- **Bronze** – Stores raw historical data in Delta tables.
- **Silver** – Cleans, validates and standardises the data.
- **Gold** – Creates business-ready dimension tables, fact tables and reporting views.

The end-to-end workflow is orchestrated using **Databricks Lakeflow Jobs**.
## Medallion Architecture

| Layer | Description |
|--------|-------------|
| **Staging** | Landing area for incoming sales data |
| **Bronze** | Stores raw source data with minimal transformation |
| **Silver** | Cleans, validates and standardises data |
| **Gold** | Business-ready star schema and reporting views |
## Project Workflow

The ETL process is orchestrated using **Databricks Lakeflow Jobs** with task dependencies.

```text
01_Load_Staging
        ↓
02_Load_Bronze
        ↓
03_Transform_Silver
      ↙          ↘
04_Load_Dim_Customer_SCD2   05_Load_Dim_Product
               ↘          ↙
             06_Load_Fact_Sales
                     ↓
          07_Create_Gold_Views
                     ↓
        08_Data_Quality_Checks
## Data Model

The Gold layer follows a **Star Schema** to support analytical reporting.

### Dimension Tables

- **dim_customer** – Stores customer information using Slowly Changing Dimension (SCD Type 2).
- **dim_product** – Stores product information.
- **dim_date** – Stores calendar and date attributes.

### Fact Table

- **fact_sales** – Stores sales transactions and references the dimension tables using surrogate keys.
## SCD Type 2 Implementation

The Customer Dimension is implemented using **Slowly Changing Dimension (SCD Type 2)**.

When a customer's details change:

- The existing record is expired by setting `IsCurrent = false`.
- A new customer record is inserted.
- Historical customer information is preserved.
- Only one record remains the current version for each customer.

This approach allows historical reporting while maintaining the latest customer information.
## Data Quality Checks

The project includes validation checks to ensure the quality of the data warehouse.

The implemented checks include:

- Duplicate order detection
- Duplicate current customer detection
- Missing dimension keys
- Invalid sales amounts
- Final warehouse validation
## Technologies Used

- Databricks
- Spark SQL
- Delta Lake
- Unity Catalog
- Databricks Lakeflow Jobs
- SQL
- Data Warehousing
- Medallion Architecture
- Star Schema
- Slowly Changing Dimension (SCD Type 2)
- GitHub

