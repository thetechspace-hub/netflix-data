# task 2: find duplicate records

import  pandas as pd
df = pd.read_csv(r"C:\Users\PALAK\OneDrive\Desktop\git project\netflix_titles.csv")
df.dropna( inplace=True)
print("THE DUPLICATE RECORD IS :",df.duplicated().sum())