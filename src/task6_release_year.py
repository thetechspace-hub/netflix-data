# task 6 : Which year has most releases?
import  pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv(r"C:\Users\PALAK\OneDrive\Desktop\git project\netflix_titles.csv")
df.dropna( inplace=True)
year = df["release_year"].value_counts().idxmax()
yeardata = df["release_year"].value_counts().max()
print(f"In year {year} has released most movie {yeardata}")
df['release_year'].hist()
plt.savefig("charts\yearly_release.png")
plt.show()