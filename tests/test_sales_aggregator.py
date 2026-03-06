import unittest
from src.sales_aggregator import aggregate_sales


class TestSalesAggregation(unittest.TestCase):

    def setUp(self):
        self.inventory = {
            "1": {"current_stock": 50},
            "2": {"current_stock": 30}
        }

    def test_multiple_sales_aggregation(self):

        sales = [
            {"product_id": "1", "transaction_date": "2024-04-01", "quantity_sold": "5"},
            {"product_id": "1", "transaction_date": "2024-04-10", "quantity_sold": "10"}
        ]

        result, _ = aggregate_sales(sales, self.inventory)

        self.assertEqual(result["1"], 15)

    def test_invalid_transaction_date(self):

        sales = [
            {"product_id": "1", "transaction_date": "invalid-date", "quantity_sold": "5"}
        ]

        result, _ = aggregate_sales(sales, self.inventory)

        self.assertEqual(result, {})

    def test_negative_quantity_ignored(self):

        sales = [
            {"product_id": "1", "transaction_date": "2024-04-01", "quantity_sold": "-5"}
        ]

        result, _ = aggregate_sales(sales, self.inventory)

        self.assertEqual(result, {})