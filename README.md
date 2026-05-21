# Health Record Symmetry

## Overview

In this project, I created a Python program that checks whether a patient's health record is symmetrical.

The health record is stored as a singly linked list. Each node stores one health metric value, such as blood sugar level or heart rate.

A symmetrical health record means the values read the same forward and backward.

---

## Problem

We are given:

head → the head of a singly linked list of health metric values

The goal is to determine whether the linked list is symmetrical.

This is also known as checking whether the linked list is a palindrome.

## Approach

I created a HealthMetricNode class to store one health metric value.

I also created a HealthRecordLinkedList class to manage the linked list.

The function isHealthRecordSymmetric takes the head of the linked list as input.

The function goes through the linked list and stores the metric values in a Python list.

Then it compares the values from the beginning and end of the list moving inward.

If all matching values are equal, the health record is symmetrical.

If any values do not match, the health record is not symmetrical.

## Clarifying Questions

Before solving, I thought about:

- Can the health record be empty? Assumed yes.
- Is an empty record considered symmetrical? Assumed yes.
- Is a single metric considered symmetrical? Yes.
- Are metric values numbers? Assumed yes.
- Should both even-length and odd-length records be checked? Yes.
- Does the linked list need to stay unchanged after checking? Yes.

## Test Cases

I used Python’s unittest to test my code.

## Normal Cases

- Odd-length symmetrical health record
- Even-length symmetrical health record
- Non-symmetrical health record

## Edge Cases

- Empty health record
- Single metric health record
- Two different metric values

## Time and Space Complexity

Time Complexity: O(n)

The function visits each node one time and then compares the values.

Space Complexity: O(n)

The function stores the health metric values in a Python list.

## Files

- health_record_symmetry.py → main solution
- test_health_record_symmetry.py → unit tests
- flowchart.md → simple diagram of how the algorithm works

## Notes

This problem helped me practice:

- using singly linked lists
- checking for symmetrical patterns
- comparing values from both sides
- writing unit tests
- thinking about normal cases and edge cases
