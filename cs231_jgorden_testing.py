#!/usr/local/bin/python3

"""
A program to work with 'unittest.TestCase' methods to confirm that the
 addition and subtraction of datetime and timedelta objects produce correct
 results.
"""

import unittest
from datetime import datetime, timedelta


class TestDateArithmetic(unittest.TestCase):
    """
    A class to test the addition and subtraction of dates and timedeltas
     using `unittest.TestCase` methods.
    """

    def setUp(self):
        self.oldest_date=datetime(1970,1,1)
        self.python_release=datetime(1994, 1, 26)
        self.python3_release=datetime(2008, 12, 3)
        self.from_oldest_to_release_delta = \
            (self.python_release - self.oldest_date)
        self.from_python3_to_release_delta = \
            (self.python3_release - self.python_release)
        self.negative_delta = self.oldest_date - self.python3_release
        self.expected_add_result01 = datetime(2018, 2, 20)
        self.expected_add_result02 = datetime(2023, 10, 11)
        self.expected_add_result03 = datetime(1955, 2, 24)
        self.expected_sub_result01 = datetime(1970, 1, 1)
        self.expected_sub_result02 = datetime(1994, 1, 26)
        self.expected_sub_result03 = datetime(2008, 12, 3)

    def test_datetime_addition(self):
        """
        Tests for addition of datetime objects with timedelta objects.
        """
        result_add_date01 = (self.python_release +
                             self.from_oldest_to_release_delta)
        result_add_date02 = (self.python3_release +
                             self.from_python3_to_release_delta)
        result_add_date03 = (self.python_release +
                             self.negative_delta)
        self.assertEqual(result_add_date01, self.expected_add_result01)
        self.assertEqual(result_add_date02, self.expected_add_result02)
        self.assertEqual(result_add_date03, self.expected_add_result03)

    def test_subtraction(self):
        """
        Tests for subtraction of datetime objects with timedelta objects.
        """
        result_sub_date01 = (self.python_release -
                             self.from_oldest_to_release_delta)
        result_sub_date02 = (self.python3_release -
                             self.from_python3_to_release_delta)
        result_sub_date03 = (self.oldest_date -
                             self.negative_delta)
        self.assertEqual(result_sub_date01, self.expected_sub_result01)
        self.assertEqual(result_sub_date02, self.expected_sub_result02)
        self.assertEqual(result_sub_date03, self.expected_sub_result03)


if __name__ == "__main__":
    unittest.main(verbosity=2)
