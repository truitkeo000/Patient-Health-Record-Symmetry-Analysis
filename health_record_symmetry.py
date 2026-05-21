"""
File: health_record_symmetry.py
Author: Keona Truitt
Course: AD 325
Description:
This program checks whether a patient's health record,
stored as a singly linked list, is symmetrical.
"""

class HealthMetricNode:
    def __init__(self, metric_value):
        self.metric_value = metric_value
        self.next = None


class HealthRecordLinkedList:
    def __init__(self):
        self.head = None

    def append(self, metric_value):
        new_node = HealthMetricNode(metric_value)

        if self.head is None:
            self.head = new_node
            return

        current = self.head

        while current.next is not None:
            current = current.next

        current.next = new_node

    def display(self):
        current = self.head

        if current is None:
            print("No health metrics in the record.")
            return

        while current is not None:
            print(current.metric_value)
            current = current.next

    def to_list(self):
        metrics = []
        current = self.head

        while current is not None:
            metrics.append(current.metric_value)
            current = current.next

        return metrics


def isHealthRecordSymmetric(head):
    values = []
    current = head

    while current is not None:
        values.append(current.metric_value)
        current = current.next

    left = 0
    right = len(values) - 1

    while left < right:
        if values[left] != values[right]:
            return False

        left += 1
        right -= 1

    return True


# Examples
if __name__ == "__main__":
    record = HealthRecordLinkedList()

    record.append(90)
    record.append(100)
    record.append(110)
    record.append(100)
    record.append(90)

    print("Patient Health Record:")
    record.display()

    print("\nIs the health record symmetrical?")
    print(isHealthRecordSymmetric(record.head))
