# Write a Python program that prints the time, names, representation format, and the preferred date time format in a simple format.

# Sample Output:
# Simple format of time:
# Tue, 13 Apr 2021 12:02:01 + 1010
# Full names and the representation:
# Tuesday, 04/13/21 April 2021 12:02:01 + 0000
# Preferred date time format:
# Tue Apr 13 12:02:01 2021
# Example 11: 04/13/21, 12:02:01, 21, 2021

from datetime import datetime

current_date = datetime.now()

print(current_date.strftime("%a %d %b %Y %X %z"))

print(current_date.strftime("%A %x %B %Y"))

print(current_date.strftime("%c %X %z"))

print(current_date.strftime("%x %X %y"))