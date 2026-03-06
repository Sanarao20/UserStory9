from datetime import datetime
import logging


def is_valid_april_transaction(date_str):
    try:
        d = datetime.strptime(date_str, "%Y-%m-%d")
        return d.year == 2024 and d.month == 4
    except:
        logging.warning(f"Invalid date: {date_str}")
        return False


def aggregate_sales(sales_records, inventory):

    aggregated = {}
    processed_transactions = 0

    for record in sales_records:

        product_id = record["product_id"]
        date = record["transaction_date"]

        try:
            qty = int(record["quantity_sold"])
        except:
            logging.warning("Invalid quantity")
            continue

        if qty < 0:
            logging.warning("Negative quantity ignored")
            continue

        if not is_valid_april_transaction(date):
            continue

        if product_id not in inventory:
            logging.warning(f"Unknown product: {product_id}")
            continue

        aggregated[product_id] = aggregated.get(product_id, 0) + qty
        processed_transactions += 1

    return aggregated, processed_transactions