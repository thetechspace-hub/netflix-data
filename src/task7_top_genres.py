# task 7 : Top 15 genres
import  pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv(r"C:\Users\PALAK\OneDrive\Desktop\git project\netflix_titles.csv")
df.dropna( inplace=True)
df['listed_in'] = df['listed_in'].str.split(', ')
df = df.explode('listed_in').reset_index(drop=True)
topgenres = df['listed_in'].value_counts().head(15)
print(topgenres)
topgenres.plot(kind= 'bar')
plt.savefig("charts\\top_15_genres.png")
plt.show()