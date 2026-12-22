# Write a Python program to add 5 seconds to the current time.

# Sample Data :
# 13:28:32.953088
# 13:28:37.953088

from datetime import datetime

current_time = datetime.now()
print(current_time.time())