# Write a Python program to select all the Sundays in a specified year.
# 52

from datetime import date, timedelta

year = 2027

d = date(year,1 ,1)
d += timedelta(days=6 - d.weekday())
while d.year == year:
    print(d)
    d += timedelta(days = 7)
