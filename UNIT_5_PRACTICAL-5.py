#5. Write a program to perform basic data analysis using Pandas Data Frame.
import pandas as pd
 
data = {
    "Name": ["Siddharth", "Mitesh", "Rahul", "Amit"],
    "Marks": [85, 90, 78, 92],
    "Age": [21, 22, 21, 23]
}
 
df = pd.DataFrame(data)
print("==============DataFrame===============")
print(df)
print("\n==============Summary Statistics===============")
print(df.describe())
print("\nAverage Marks :", df["Marks"].mean())
print("Max Marks :", df["Marks"].max())
