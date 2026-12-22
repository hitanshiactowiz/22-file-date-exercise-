# Write a Python program to get the current week. 


import datetime
today = datetime.date.today()
week_number = today.strftime("%U")
print(week_number)


# from datetime import date
# import isocalendar

# now = date.today()
# week_number = isocalendar(now).week
# print(f"Current week number: {week_number}")