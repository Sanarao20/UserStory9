import csv
import json


def generate_inventory_report(results, file_path):

    fields = [
        "product_id",
        "product_name",
        "category",
        "current_stock",
        "total_sold_quantity",
        "final_stock",
        "stock_status",
        "total_sales_value"
    ]

    with open(file_path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(results)


def generate_summary(results, transactions_processed, output_file):

    total_sales = sum(r["total_sales_value"] for r in results)
    low_stock = sum(1 for r in results if r["stock_status"] == "LOW_STOCK")
    out_stock = sum(1 for r in results if r["stock_status"] == "OUT_OF_STOCK")

    summary = {
        "total_products": len(results),
        "total_transactions_processed": transactions_processed,
        "total_sales_value": total_sales,
        "low_stock_products": low_stock,
        "out_of_stock_products": out_stock
    }

    with open(output_file, "w") as f:
        json.dump(summary, f, indent=4)