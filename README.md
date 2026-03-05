# UserStory9
This is Python-based Inventory Reconciliation &amp; Sales Analysis Engine that processes inventory and sales data, aggregates product sales, updates stock levels, detects low/out-of-stock items, and generates CSV and JSON reports. Includes logging, error handling, and unit tests using the unittest framework.

# Inventory Reconciliation & Sales Analysis Engine

## Project Overview

The **Inventory Reconciliation & Sales Analysis Engine** is a Python-based data processing system designed to help e-commerce operations teams reconcile product inventory using sales transaction data. The application processes inventory and sales datasets, applies business rules, updates stock levels, and generates structured reports that help identify inventory issues such as low-stock or out-of-stock products.

The system ensures reliable processing by validating transactions, safely handling invalid data, and logging errors without interrupting execution. The project also includes unit tests to verify the correctness of the core business logic.

## Features

* Reads inventory and sales data from CSV files
* Filters valid sales transactions (April 2024 only)
* Aggregates sales per product
* Reconciles inventory levels based on sales
* Detects low-stock and out-of-stock products
* Handles invalid data safely using logging
* Generates structured output reports (CSV and JSON)
* Includes unit tests using Python's `unittest` framework

## Project Structure

```
project/
│
├── data/
│   ├── inventory.csv
│   └── sales_transactions.csv
│
├── src/
│   ├── loader.py
│   ├── sales_aggregator.py
│   ├── inventory_engine.py
│   ├── reporter.py
│   └── main.py
│
├── tests/
│   ├── test_sales_aggregator.py
│   └── test_inventory_engine.py
│
├── logs/
│   └── inventory.log
│
├── inventory_reconciliation.csv
├── sales_summary.json
└── README.md
```

## Business Rules Implemented

### Sales Filtering

* Only transactions from **April 2024** are processed.
* Transactions with **invalid dates** are ignored and logged.
* **Negative quantities** are ignored.
* Transactions with **unknown product IDs** are logged and skipped.

### Sales Aggregation

* Total quantity sold is calculated **per product**.

### Inventory Reconciliation

```
final_stock = current_stock - total_sold_quantity
```

* If `final_stock < 0`, it is set to **0** and marked as `STOCK_ERROR`.

### Stock Status Rules

| Final Stock | Status       |
| ----------- | ------------ |
| 0           | OUT_OF_STOCK |
| 1–10        | LOW_STOCK    |
| >10         | AVAILABLE    |

## Output Files

### 1. Inventory Reconciliation Report (CSV)

`inventory_reconciliation.csv`

Contains:

* product_id
* product_name
* category
* current_stock
* total_sold_quantity
* final_stock
* stock_status
* total_sales_value

### 2. Sales Summary Report (JSON)

`sales_summary.json`

Contains:

* total_products
* total_transactions_processed
* total_sales_value
* low_stock_products
* out_of_stock_products

## Logging

The application logs important events and errors to:

```
logs/inventory.log
```

Examples of logged issues:

* Invalid transaction dates
* Unknown product IDs
* Negative sales quantities

Logging ensures the application does not crash due to bad data.

## How to Run the Project

### Step 1 – Navigate to Project Directory

```
cd project
```

### Step 2 – Run the Application

```
python3 src/main.py
```

### Expected Output

The following files will be generated:

```
inventory_reconciliation.csv
sales_summary.json
logs/inventory.log
```

## Running Unit Tests

The project includes unit tests for the core modules.

Run tests using:

```
python3 -m unittest discover tests -v
```

Example output:

```
Ran 9 tests in 0.007s
OK
```
## Assumptions & Edge Cases Handled

* Invalid transaction dates are ignored.
* Sales with negative quantities are skipped.
* Transactions referencing unknown product IDs are logged.
* Inventory values never become negative.
* Missing or inconsistent data does not crash the application.
* Only April 2024 transactions are considered for analysis.

## Technologies Used

* Python 3
* CSV & JSON file processing
* Python `logging` module
* Python `unittest` for testing

## Future Improvements

* Add database integration for large datasets
* Build API endpoints for real-time reporting
* Add visualization dashboards for sales analytics
* Implement automated data validation pipelines
