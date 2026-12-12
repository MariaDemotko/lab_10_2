import unittest

from src.lab_10_1 import Pipline
from src.lab_10_1.factories import create_category_filter, create_discount_applier


class PipelineTests(unittest.TestCase):
    def test_process(self):
        items = [(100, "куртка", "одежда"), (300, "книга", "книги")]
        pipeline = Pipline([create_category_filter("одежда"), create_discount_applier(10)])
        self.assertEqual(pipeline.process(items, verbose=False), [(90, "куртка", "одежда")])

    def test_length_and_iteration(self):
        operations = [create_discount_applier(10), create_category_filter("одежда")]
        pipeline = Pipline(operations)
        self.assertEqual(len(pipeline), 2)
        self.assertEqual(list(pipeline), operations)
