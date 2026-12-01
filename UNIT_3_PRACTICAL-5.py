#5. Write a program to display current date and time using date time module.
from datetime import datetime
now = datetime.now()
print("Current Date and Time (Raw):", now)
formatted_now = now.strftime("%Y-%m-%d %H:%M:%S")
print("Current Date and Time (Formatted):", formatted_now)
