# Write a Python program to test the third Tuesday of a month.

from datetime import datetime
import calendar

current_date = datetime.today()
# current_month = current_date.strftime("%m")
print(current_date)

count = 0
total_days = calendar.monthrange(current_date.year, current_date.month)[1]

for day in range(1, total_days + 1):  
    # print(day)
    if datetime.datetime.date(current_date.year, current_date.month, day).weekday() == 2:  
        count += 1

# print(count)

