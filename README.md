# Databricks Sales Data Engineering Project

## Project Overview

This project demonstrates an end-to-end Sales Data Engineering solution built using **Databricks**, **Spark SQL**, **Delta Lake**, and **Unity Catalog**.

The solution follows the **Medallion Architecture (Staging → Bronze → Silver → Gold)** to ingest, clean, transform, and model raw sales data into a business-ready data warehouse.

The project includes:

- End-to-end ETL pipeline
- Medallion Architecture
- Customer Dimension (SCD Type 2)
- Product Dimension
- Sales Fact Table
- Gold Reporting Views
- Data Quality Validation
- Databricks Lakeflow Job orchestration
- SQL Warehouse reporting

---

# Business Scenario

A retail company receives daily sales transaction data from multiple operational systems.

The business requires a modern cloud-based data warehouse capable of:

- Storing raw historical data
- Tracking customer changes over time
- Producing analytics-ready datasets
- Supporting reporting and business intelligence
- Maintaining high data quality

This project simulates a real-world enterprise data engineering solution using Databricks.

---

# Solution Architecture

The project follows the Medallion Architecture.

| Layer | Purpose |
|-------|---------|
| **Staging** | Landing area for raw source data |
| **Bronze** | Stores raw historical data in Delta tables |
| **Silver** | Cleans, validates and standardises source data |
| **Gold** | Business-ready star schema and reporting views |

---

# Architecture Diagram

![Architecture Diagram](Screenshots/03_workflow_diagram.png)

---

# Databricks Lakeflow Job

The entire ETL process is orchestrated using **Databricks Lakeflow Jobs**.

The workflow automatically executes each notebook in the correct order.

![Databricks Job](Screenshots/01_databricks_job.png)

---

# Pipeline Execution

The project pipeline executes the complete end-to-end workflow.

![Pipeline](Screenshots/02_pipeline.png)

---

# Project Workflow

The notebooks execute in the following sequence:

```text
00-setup
      │
      ▼
01_Load_Staging
      │
      ▼
02_Load_Bronze
      │
      ▼
03_Transform_Silver
     /          \
    ▼            ▼
04_Load_Dim_Customer_SCD2
05_Load_Dim_Product
      \         /
       ▼       ▼
   06_Load_Fact_Sales
           │
           ▼
07_Create_Gold_Views
           │
           ▼
08_Data_Quality_Checks
           │
           ▼
09_Final_Project_Validation
```

---

# Data Model

The Gold layer follows a **Star Schema** to support analytical reporting.

## Dimension Tables

- **dim_customer** – Customer Dimension using Slowly Changing Dimension Type 2
- **dim_product** – Product Dimension

## Fact Table

- **fact_sales** – Stores sales transactions linked to customer and product dimensions.

---

# Slowly Changing Dimension (SCD Type 2)

The Customer Dimension implements **Slowly Changing Dimension Type 2**.

When customer information changes:

- Existing records are expired
- A new customer record is inserted
- Customer history is preserved
- Only one record remains active for each customer

This enables historical reporting while maintaining current customer information.

---

# Data Quality Checks

The solution performs multiple validation checks including:

- Duplicate customer detection
- Duplicate order detection
- Missing dimension keys
- Invalid sales values
- Record count validation
- Final warehouse validation

---

# Technologies Used

- Databricks
- Spark SQL
- Delta Lake
- Unity Catalog
- Databricks Lakeflow Jobs
- Databricks SQL Warehouse
- SQL
- Data Warehousing
- Medallion Architecture
- Star Schema
- Slowly Changing Dimension (SCD Type 2)
- GitHub

---

# Repository Structure

```
databricks-sales-data-engineering/
│
├── notebooks/
│   ├── 00-setup.py
│   ├── 01_Load_Staging.py
│   ├── 02_Load_Bronze.py
│   ├── 03_Transform_Silver.py
│   ├── 04_Load_Dim_Customer_SCD2.py
│   ├── 05_Load_Dim_Product.py
│   ├── 06_Load_Fact_Sales.py
│   ├── 07_Create_Gold_Views.py
│   ├── 08_Data_Quality_Checks.py
│   └── 09_Final_Project_Validation.py
│
├── Screenshots/
│   ├── 01_databricks_job.png
│   ├── 02_pipeline.png
│   └── 03_workflow_diagram.png
│
└── README.md
```

---

# Key Learning Outcomes

Through this project I gained practical experience in:

- Designing a Medallion Architecture
- Building end-to-end ETL pipelines
- Working with Delta Lake
- Implementing Slowly Changing Dimension Type 2
- Creating fact and dimension tables
- Building Gold reporting views
- Orchestrating workflows using Databricks Lakeflow Jobs
- Validating data quality
- Querying data using Databricks SQL Warehouse
- Managing a Data Engineering project using GitHub

---

# Future Improvements

Potential future enhancements include:

- Incremental data loading
- Change Data Capture (CDC)
- Automated testing
- CI/CD deployment
- Power BI integration
- Parameterised environments
- Performance optimisation
