import unittest

from src.lab_10_1.decorators import count_calls, retry


class DecoratorsTests(unittest.TestCase):
    def test_count_calls(self):
        @count_calls
        def double(value):
            return value * 2

        self.assertEqual(double.call_count, 0)
        self.assertEqual(double(3), 6)
        self.assertEqual(double(4), 8)
        self.assertEqual(double.call_count, 2)
        self.assertEqual(double.__name__, "double")

    def test_retry(self):
        attempts = []

        @retry(times=3)
        def get_value():
            attempts.append(1)
            if len(attempts) < 3:
                raise ValueError("повтор")
            return 42

        self.assertEqual(get_value(), 42)
        self.assertEqual(len(attempts), 3)
