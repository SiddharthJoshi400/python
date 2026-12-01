#7. Write a program to handle missing data using drop na and fill na methods.
import pandas as pd
import numpy as np
 
data = {
    "Name": ["Siddharth", "Mitesh", "Rahul", "Amit"],
    "Marks": [85, np.nan, 78, np.nan]
}
 
df = pd.DataFrame(data)
print("Original DataFrame :")
print(df)
print("\nAfter dropna() :")
print(df.dropna())
print("\nAfter fillna() :")
print(df.fillna(df["Marks"].mean()))
