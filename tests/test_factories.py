import unittest

from src.lab_10_1.factories import (
    create_category_filter,
    create_discount_applier,
    create_pipeline,
    create_tax_calculator,
)


class FactoriesTests(unittest.TestCase):
    def test_discount(self):
        items = [(100, "куртка", "одежда")]
        self.assertEqual(create_discount_applier(10)(items), [(90, "куртка", "одежда")])

    def test_filter_then_tax(self):
        items = [(100, "куртка", "одежда"), (300, "книга", "книги")]
        process = create_pipeline([create_category_filter("одежда"), create_tax_calculator(0.2)])
        self.assertEqual(process(items), [(120, "куртка", "одежда")])
