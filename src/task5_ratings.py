# task 5 : Most common ratings
import  pandas as pd
df = pd.read_csv(r"C:\Users\PALAK\OneDrive\Desktop\git project\netflix_titles.csv")
df.dropna( inplace=True)
rating = df['rating'].value_counts().idxmax()
count = df['rating'].value_counts().max()
print(f'Most comman rating is {rating} and it appears {count} times.')
