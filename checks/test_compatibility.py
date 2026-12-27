import unittest
from mizik.duration import format_duration


class DurationTests(unittest.TestCase):
    def test_duration(self):
        for seconds, expected in [(0, "0:00"), (59.9, "0:59"), (61, "1:01"), (3661, "61:01")]:
            with self.subTest(seconds=seconds):
                self.assertEqual(format_duration(seconds), expected)
