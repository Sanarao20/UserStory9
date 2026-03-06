import unittest
from src.inventory_engine import reconcile_inventory, compute_stock_status


class TestInventoryEngine(unittest.TestCase):

    def test_inventory_reduction(self):

        inventory = {
            "1": {"product_name":"A","category":"cat","current_stock":20,"unit_price":10}
        }

        sales = {"1": 5}

        result = reconcile_inventory(inventory, sales)

        self.assertEqual(result[0]["final_stock"], 15)

    def test_inventory_not_negative(self):

        inventory = {
            "1": {"product_name":"A","category":"cat","current_stock":5,"unit_price":10}
        }

        sales = {"1": 10}

        result = reconcile_inventory(inventory, sales)

        self.assertEqual(result[0]["final_stock"], 0)

    def test_zero_stock_status(self):

        self.assertEqual(compute_stock_status(0), "OUT_OF_STOCK")

    def test_available_status(self):

        self.assertEqual(compute_stock_status(20), "AVAILABLE")

    def test_low_stock_status(self):

        self.assertEqual(compute_stock_status(5), "LOW_STOCK")

    def test_out_of_stock_status(self):

        self.assertEqual(compute_stock_status(0), "OUT_OF_STOCK")