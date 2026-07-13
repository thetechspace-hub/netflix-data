# task 3: handle missing data

import  pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv(r"C:\Users\PALAK\OneDrive\Desktop\git project\netflix_titles.csv")
df.dropna( inplace=True)
