#task 4 : top 10 countries

import  pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv(r"C:\Users\PALAK\OneDrive\Desktop\git project\netflix_titles.csv")
df.dropna( inplace=True)
top10 = df["country"].value_counts().head(10)
print(f"Top 10 Country which producess more Movie and TV Show : {top10}")
top10.plot(kind='pie')
plt.show()
plt.savefig("charts\\top_10_countries.png")
