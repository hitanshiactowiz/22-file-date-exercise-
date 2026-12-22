# Write a Python program to subtract five days from the current date.

# Sample Date :
# Current Date : 2015-06-22
# 5 days before Current Date : 2015-06-17

from datetime import datetime, timedelta


current_date = datetime.now()
today_date = current_date.date()
print(today_date)
before_date = today_date - timedelta(days=5)
print(before_date)