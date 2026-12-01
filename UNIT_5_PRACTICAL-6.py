#6. Write a program to create a Data Frame from CSV or Excel files.
import pandas as pd
 
# creating a sample CSV file first
sample = pd.DataFrame({
    "Roll_No": [101, 102, 103],
    "Name": ["Siddharth", "Mitesh", "Rahul"]
})
sample.to_csv("students.csv", index=False)
 
# reading from CSV
df_csv = pd.read_csv("students.csv")
print("==============DataFrame from CSV===============")
print(df_csv)
 
# reading from Excel (requires openpyxl)
# df_excel = pd.read_excel("students.xlsx")
# print(df_excel)
