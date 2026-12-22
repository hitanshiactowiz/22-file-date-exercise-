# Write a Python program to get a list of dates between two dates.

from datetime import date , timedelta

start_date = date(2027, 12 , 1)
end_date = date(2027, 12, 5)

current_date = start_date

while current_date <= end_date:
    print(current_date)
    current_date += timedelta(days=1)