#9. Write a program to use re module functions such as match search and find all.
import re
string="this is the python script python1 , python3"
target=re.compile(r"p\w\w\w\w\w")
search=target.search(string)
print(search.group())

match_a=re.match(r"this is the python script",string)
print(match_a.group() if match_a else "not match")

find_All=[ target.findall(string) if target else "not match"]
print(find_All)

