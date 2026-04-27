import pandas as pd

def load_data():
    return pd.read_csv("data/songs.csv")

def retrieve_songs(query, df):
    query = query.lower()

    results = df[
        df["mood"].str.lower().str.contains(query, na=False) |
        df["genre"].str.lower().str.contains(query, na=False) |
        df["title"].str.lower().str.contains(query, na=False) |
        df["artist"].str.lower().str.contains(query, na=False)
    ]

    return results.head(5)
    
    return results.head(5)