#8. Write a program to plot line bar histogram and pie charts using Python.
import matplotlib.pyplot as plt
 
subjects = ["Python", "DBMS", "OS", "AI"]
marks = [85, 90, 78, 88]
 
# 1. Line Chart
plt.figure()
plt.plot(subjects, marks, marker="o")
plt.title("Line Chart - Marks")
plt.show()
 
# 2. Bar Chart
plt.figure()
plt.bar(subjects, marks)
plt.title("Bar Chart - Marks")
plt.show()
 
# 3. Histogram
plt.figure()
plt.hist(marks, bins=4)
plt.title("Histogram - Marks")
plt.show()
 
# 4. Pie Chart
plt.figure()
plt.pie(marks, labels=subjects, autopct="%1.1f%%")
plt.title("Pie Chart - Marks")
plt.show()
