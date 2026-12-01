#8. Write a program to demonstrate basic regular expression pattern matching.
import re
phone_pattern = re.compile(r"\d{3}-\d{3}-\d{4}")

match1 = phone_pattern.search("Call me at 123-456-7890")
match2 = phone_pattern.search("Office: 987-654-3210")

print(match1.group()) 
print(match2.group())  

text = "Python 3.12 is great"

result1 = re.match(r"python",text)
print(result1.group() if result1 else "No match")
result2 = re.match(r"\d+", text)
print("Match found" if result2 else "No match")
