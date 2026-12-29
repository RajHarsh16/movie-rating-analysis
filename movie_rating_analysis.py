from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt

Path("screenshots").mkdir(exist_ok=True)

# 1. Load dataset
df = pd.read_csv("dataset/movies.csv")

# 2. Explore dataset
print("\nFIRST 5 RECORDS")
print(df.head())
print("\nDATASET SHAPE")
print(df.shape)
print("\nDATA TYPES")
print(df.dtypes)
print("\nSUMMARY")
print(df.describe(numeric_only=True))

# 3. Check missing values
print("\nMISSING VALUES")
print(df.isnull().sum())

# 4. Top 10 movies by rating
top_movies = df.sort_values("Rating", ascending=False).head(10)
print("\nTOP 10 MOVIES")
print(top_movies[["Title", "Rating", "Year", "Genre"]].to_string(index=False))

# 5. Average rating by genre
genre_rating = df.groupby("Genre")["Rating"].mean().sort_values(ascending=False)
print("\nAVERAGE RATING BY GENRE")
print(genre_rating)

# 6. Movies released by year
year_count = df.groupby("Year").size().sort_index()
print("\nMOVIES BY YEAR")
print(year_count)

# 7. Visualizations
plt.figure(figsize=(10, 5))
plt.bar(top_movies["Title"], top_movies["Rating"])
plt.xticks(rotation=70, ha="right")
plt.ylabel("Rating")
plt.title("Top 10 Movies by Rating")
plt.tight_layout()
plt.savefig("screenshots/top_10_movies.png", dpi=150)
plt.show()

plt.figure(figsize=(8, 5))
genre_rating.plot(kind="bar")
plt.ylabel("Average Rating")
plt.title("Average Movie Rating by Genre")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("screenshots/genre_average_rating.png", dpi=150)
plt.show()
