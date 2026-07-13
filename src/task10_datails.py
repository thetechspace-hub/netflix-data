#  task 10 : ENTER YOUR MOVIE NAME AND ACCESS THEIR ALL DETAILS  
import  pandas as pd
df = pd.read_csv(r"C:\Users\PALAK\OneDrive\Desktop\git project\netflix_titles.csv")
df.dropna( inplace=True)
title = input("Enter movie title: ")
print("Title:",df[df['title']==title]['title'].iloc[0],
"\nType:",df[df['title']==title]['type'].iloc[0],
"\nShow ID:",df[df['title']==title]['show_id'].iloc[0],
"\nDirector:",df[df['title']==title]['director'].iloc[0],
"\nCast:",df[df['title']==title]['cast'].iloc[0],
"\nCountry:",df[df['title']==title]['country'].iloc[0],
"\nDate Added to Netflix:",df[df['title']==title]['date_added'].iloc[0],
"\nRelease Year:",df[df['title']==title]['release_year'].iloc[0],
"\nRating:",df[df['title']==title]['rating'].iloc[0],
"\nDuration:",df[df['title']==title]['duration'].iloc[0],
"\nGenre:",df[df['title']==title]['listed_in'].iloc[0],
"\nDescription:",
df[df['title']==title]['description'].iloc[0]
)

