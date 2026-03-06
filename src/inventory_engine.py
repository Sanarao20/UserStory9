def compute_stock_status(final_stock):

    if final_stock == 0:
        return "OUT_OF_STOCK"
    elif 1 <= final_stock <= 10:
        return "LOW_STOCK"
    else:
        return "AVAILABLE"


def reconcile_inventory(inventory, aggregated_sales):

    results = []

    for product_id, data in inventory.items():

        sold = aggregated_sales.get(product_id, 0)

        final_stock = data["current_stock"] - sold

        if final_stock < 0:
            final_stock = 0
            status = "STOCK_ERROR"
        else:
            status = compute_stock_status(final_stock)

        total_sales_value = sold * data["unit_price"]

        results.append({
            "product_id": product_id,
            "product_name": data["product_name"],
            "category": data["category"],
            "current_stock": data["current_stock"],
            "total_sold_quantity": sold,
            "final_stock": final_stock,
            "stock_status": status,
            "total_sales_value": total_sales_value
        })

    return results