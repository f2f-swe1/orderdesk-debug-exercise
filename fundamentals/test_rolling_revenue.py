import unittest
from datetime import date

from rolling_revenue import rolling_average


class VisibleTests(unittest.TestCase):
    def test_simple_run(self):
        daily = {date(2024, 3, 1): 10, date(2024, 3, 2): 20, date(2024, 3, 3): 30}
        self.assertEqual(
            rolling_average(daily, window=2),
            [(date(2024, 3, 1), 10.0), (date(2024, 3, 2), 15.0), (date(2024, 3, 3), 25.0)],
        )

    def test_empty(self):
        self.assertEqual(rolling_average({}), [])


if __name__ == "__main__":
    unittest.main()
