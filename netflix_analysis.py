import pandas as pd 
df = pd.read_csv("netflix_analysis.csv")
print(df.head())
print(df.info())
print(df.shape)
print(df.columns)
print(df.isnull().sum())
print(df["type"].value_counts())
print(df["country"].value_counts())
print(df["rating"].value_counts())
print(df["release_year"].value_counts())

import matplotlib.pyplot as plt

genre_data = df['listed_in'].str.split(',', expand=True).stack()

top_genres = genre_data.value_counts().head(10)

plt.bar(top_genres.index, top_genres.values)

plt.title("Most Popular Genres")

plt.xlabel("Genres")

plt.ylabel("Count")

plt.xticks(rotation=90)

plt.show()
top_country = df['country'].value_counts().head(10)

plt.bar(top_country.index, top_country.values)

plt.title("Top 10 Countries")

plt.xlabel("Country")

plt.ylabel("Content Count")

plt.xticks(rotation=90)

plt.show()

type_count = df['type'].value_counts()

plt.bar(type_count.index,
        type_count.values)

plt.title("Movies vs TV Shows")

plt.xlabel("Content Type")

plt.ylabel("Count")

plt.show()
year_data = df['release_year'].value_counts().head(15)

plt.plot(year_data.index,
         year_data.values)

plt.title("Netflix Content Trend")

plt.xlabel("Year")

plt.ylabel("Number of Releases")

plt.show()

genre_data = df['listed_in'].str.split(',', expand=True).stack()

top_genres = genre_data.value_counts()

print(top_genres.head())

popular_movies = df[df['listed_in'].str.contains('Drama', na=False)]

top_5 = popular_movies.head(5)

print(top_5[['title', 'listed_in', 'rating']])

high_rated = df[df['rating'] == 'TV-MA']

top_5 = high_rated.head(5)

print(top_5[['title', 'rating', 'listed_in']])