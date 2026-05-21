"""
File: test_health_record_symmetry.py
Author: Keona Truitt
Course: AD 325
Description:
Unit tests for checking whether a health record linked list is symmetrical.
"""

import unittest
from health_record_symmetry import HealthRecordLinkedList, isHealthRecordSymmetric


class TestHealthRecordSymmetry(unittest.TestCase):

    def build_list(self, values):
        record = HealthRecordLinkedList()

        for value in values:
            record.append(value)

        return record

    # -------- Normal Cases --------
    def test_odd_length_symmetric_record(self):
        record = self.build_list([90, 100, 110, 100, 90])

        self.assertTrue(isHealthRecordSymmetric(record.head))

    def test_even_length_symmetric_record(self):
        record = self.build_list([72, 80, 80, 72])

        self.assertTrue(isHealthRecordSymmetric(record.head))

    def test_non_symmetric_record(self):
        record = self.build_list([90, 95, 100, 110])

        self.assertFalse(isHealthRecordSymmetric(record.head))

    # -------- Edge Cases --------
    def test_empty_record(self):
        record = self.build_list([])

        self.assertTrue(isHealthRecordSymmetric(record.head))

    def test_single_metric_record(self):
        record = self.build_list([98])

        self.assertTrue(isHealthRecordSymmetric(record.head))

    def test_two_different_metrics(self):
        record = self.build_list([80, 90])

        self.assertFalse(isHealthRecordSymmetric(record.head))


if __name__ == "__main__":
    unittest.main()
