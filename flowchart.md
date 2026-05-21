# Flowchart

Start
 |
 v
Receive head of health record linked list
 |
 v
Create empty values list
 |
 v
Loop through linked list
 |
 v
Add each metric value to values list
 |
 v
Set left pointer to start of values list
 |
 v
Set right pointer to end of values list
 |
 v
Compare values[left] and values[right]
 |
 v
Are they equal?
 |          |
Yes        No
 |          |
Move       Return False
pointers
inward
 |
 v
Repeat until left >= right
 |
 v
Return True
 |
 v
End
