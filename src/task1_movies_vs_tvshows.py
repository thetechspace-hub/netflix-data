
#task 1 : count Movies and TV show

import  pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv(r"C:\Users\PALAK\OneDrive\Desktop\git project\netflix_titles.csv")
df.dropna( inplace=True)
print(df[df.isna().any(axis=1)])                                                        #print those rows which data is missing
movie = df[df['type']=='Movie']['type'].value_counts().iloc[0]
tvshow = df[df['type']=='TV Show']['type'].shape[0]
print( f"Total value of movie is {movie} and TV Show is {tvshow}")                       #print total value of movie and tvshow                                                                         #show by bar and pie chart
plt.subplot(1,2,1)
plt.bar(['Movie','TV show'],[movie,tvshow])                                            
plt.title('TOTAL VALUE OF MOVIE AND TVSHOW')
plt.subplot(1,2,2)                                                                       
plt.pie([movie,tvshow],labels=["Movie","TV Show"],autopct="%1.1f%%")
plt.title('MOVIE vs TVSHOW')
plt.savefig("charts\movie_vs_tvshow.png")     
plt.show()