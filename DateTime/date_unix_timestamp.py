# Write a Python program to convert a date to a Unix timestamp.

from datetime import datetime

current_date = datetime.today()

print(current_date.timestamp())