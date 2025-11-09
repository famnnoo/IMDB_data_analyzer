import pandas as pd

df = pd.read_csv("imdb_top_1000.csv")
df["Genre"] = df["Genre"].str.split(",")

df_exploded = df.explode("Genre")
df_exploded["Genre"] = df_exploded["Genre"].str.strip()

director_genre_votes = (
    df_exploded.groupby(["Director", "Genre"])["No_of_Votes"]
    .sum()
    .reset_index()
)

top_genre_by_director = director_genre_votes.loc[
    director_genre_votes.groupby("Director")["No_of_Votes"].idxmax()
]
top_genre_by_director = top_genre_by_director.sort_values("Director")

print(top_genre_by_director.head(20))
