# RetailX — Business Requirements

## 1. Project Overview

RetailX is an end-to-end retail data engineering
platform designed to consolidate data from multiple
retail business systems into a central analytical
platform.

The platform will support reliable data ingestion,
processing, storage, transformation and reporting.

## 2. Business Problem

Retail businesses often maintain separate systems
for customers, products, orders, payments and inventory.

This makes it difficult to obtain a consistent view
of business performance.

RetailX aims to solve this problem by integrating
these data sources into a central data platform.

## 3. Data Sources

| Source | Description |
|---|---|
| Customer system | Customer information |
| Product catalogue | Products and categories |
| Order management | Orders and order items |
| Payment system | Payments and refunds |
| Inventory system | Stock levels and movements |
| Procurement system | Suppliers and purchase orders |

Historical e-commerce data will be based on the
public Olist dataset.

Inventory and procurement data will initially
be synthetically generated.

## 4. Business Requirements

BR-01: Consolidate data from multiple source systems.

BR-02: Maintain historical raw data.

BR-03: Clean and validate incoming data.

BR-04: Support incremental data ingestion.

BR-05: Identify duplicate and invalid records.

BR-06: Build analytical data models.

BR-07: Provide business performance metrics.

BR-08: Monitor pipeline execution and failures.

## 5. Business KPIs

- Total revenue
- Monthly revenue
- Average order value
- Number of orders
- Order cancellation rate
- Top-selling products
- Revenue by category
- Revenue by geographical region
- Repeat customer rate
- Inventory availability

## 6. Expected Deliverables

- Cloud-based data lake
- Automated ingestion pipelines
- Distributed PySpark transformations
- Curated Delta Lake datasets
- Snowflake analytical warehouse
- dbt transformation models
- Airflow orchestration
- Automated data quality tests
- Business intelligence dashboards
- Technical documentation
