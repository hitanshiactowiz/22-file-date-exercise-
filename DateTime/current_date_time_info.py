# Write a Python program to get the current date and time information

from datetime import datetime

current_date_time = datetime.now()

print(current_date_time.date())
print(current_date_time.time())