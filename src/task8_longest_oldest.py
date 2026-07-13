# task 8 : taskLongest movie and tv show 

import  pandas as pd
df = pd.read_csv(r"C:\Users\PALAK\OneDrive\Desktop\git project\netflix_titles.csv")
df.dropna( inplace=True)
movie = df[df['type']=='Movie'].copy()
movie['duration']=movie['duration'].str.extract('(\d+)').astype(int)
maxmovie = str(movie['duration'].max()) + ' min'
maxmovie_title = df[df['duration'] == maxmovie]['title'].iloc[0]
minmovie = str(movie['duration'].min()) + ' min'
minmovie_title = df[df['duration'] == minmovie]['title'].iloc[0]
print(f'The tasklongest Movie is {maxmovie_title} which have {maxmovie}.\nAnd tasksmaller Movie is {minmovie_title} which have {minmovie}.')


shows = df[df['type'] == 'TV Show'].copy()
# shows['duration'] = shows['duration'].str.replace('Seasons','').str.replace('Season','').astype(int)
shows['duration'] = shows['duration'].str.extract('(\d+)').astype(int)
maxshow = str(shows['duration'].max())+ ' Seasons'
maxshow_title = df[df['duration'] == maxshow]['title'].iloc[0]
minshow = str(shows['duration'].min())+ ' Season'
minshow_title = df[df['duration'] == minshow]['title'].iloc[0]
print(f'The tasklongest TV Show is {maxshow_title} which have {maxshow}.\nAnd tasksmaller TV Show is {minshow_title} which have {minshow}.')

