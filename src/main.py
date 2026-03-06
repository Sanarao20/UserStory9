import os
import logging

from loader import load_inventory, load_sales
from sales_aggregator import aggregate_sales
from inventory_engine import reconcile_inventory
from reporter import generate_inventory_report, generate_summary


BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

data_path = os.path.join(BASE_DIR, "data")
log_path = os.path.join(BASE_DIR, "logs")

os.makedirs(log_path, exist_ok=True)

logging.basicConfig(
    filename=os.path.join(log_path, "inventory.log"),
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def main():

    inventory_file = os.path.join(data_path, "inventory.csv")
    sales_file = os.path.join(data_path, "sales_transactions.csv")

    inventory = load_inventory(inventory_file)
    sales = load_sales(sales_file)

    aggregated_sales, processed = aggregate_sales(sales, inventory)

    results = reconcile_inventory(inventory, aggregated_sales)

    output_csv = os.path.join(BASE_DIR, "inventory_reconciliation.csv")
    output_json = os.path.join(BASE_DIR, "sales_summary.json")

    generate_inventory_report(results, output_csv)
    generate_summary(results, processed, output_json)

    print("Processing completed successfully")


if __name__ == "__main__":
    main()