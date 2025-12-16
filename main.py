# Importing pandas and matplotlib
import pandas as pd
import matplotlib.pyplot as plt

# Read in the Netflix CSV as a DataFrame
netflix_df = pd.read_csv("netflix_data.csv")

# if netflix_df["release_year"] <= 1999:
#    duration = sum(netflix_df["duration"])/netflix_df.count()
#    print(duration)

# print(netflix_df.dtypes)

# How do I select specifics subset of a dataFrame?
duration = netflix_df["duration"]
print(duration.head())

duration_shape = netflix_df["duration"].shape
print(duration_shape)

duration_year = netflix_df[["duration", "release_year"]]
print(duration_year.head())

# How do I filter specific rows from a DataFrame?
print(f"How do I filter specific rows from a DataFrame?")

movies_release_90s = netflix_df[(netflix_df["release_year"] >= 1990) & (netflix_df["release_year"] <= 1999) & (netflix_df["type"] == 'Movie')]
# movies_release_90s = netflix_df[netflix_df["type"] == 'Movie']
print(movies_release_90s.head())
print(f"Movies durations: ")
print(movies_release_90s["duration"])

print("trim results")
trim_movies_release_90s = movies_release_90s["duration"].str.removesuffix(" min").astype(int)
print(trim_movies_release_90s)

print(f"most frequent movie duration in the 1990s: ")
print(trim_movies_release_90s.mode()[0])

short_movies = trim_movies_release_90s < 90
count = short_movies.shape[0]
print(count)

