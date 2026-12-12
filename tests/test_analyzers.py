import unittest

from src.lab_10_1 import ShoppingCart
from src.lab_10_1.factories import create_category_filter


class ShoppingCartTests(unittest.TestCase):
    def test_apply_operation(self):
        cart = ShoppingCart([(100, "куртка", "одежда"), (300, "книга", "книги")])
        operation = create_category_filter("одежда")
        cart(operation)
        self.assertEqual(len(cart), 1)
        self.assertEqual(cart.history(), [operation.__name__])

    def test_string_shows_first_three_products(self):
        cart = ShoppingCart([(100, name, "одежда") for name in ("а", "б", "в", "г")])
        self.assertIn("в (", str(cart))
        self.assertNotIn("г (", str(cart))
