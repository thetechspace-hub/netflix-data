# task 9 : Oldest movie
import  pandas as pd
df = pd.read_csv(r"C:\Users\PALAK\OneDrive\Desktop\git project\netflix_titles.csv")
df.dropna( inplace=True)
oldmovieyear = df['release_year'].min()
oldmoviename = df[df['release_year'] == oldmovieyear]['title'].iloc[0]
print(f'The oldest movie is {oldmoviename} which release in {oldmovieyear}')
