import sqlite3
import pandas as pd 
import os 
import random 
import ast

# Paths

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR,"..","db", "manga.db")

# Connect to database and read manga table 

conn = sqlite3.connect(DB_PATH)
cur = conn.cursor()
genres_df = pd.read_sql("SELECT manga_id, genres FROM manga", conn)

# Convert genres column into series Data Type 

genres_df['genres'] = genres_df['genres'].apply(lambda x: ast.literal_eval(x) if pd.notnull(x) else [])

# Parse genre strings into lists using ast.literal_eval

genres_df = genres_df.explode('genres')
print(genres_df['genres'])

# Remove whitespace from genres column

genres_df['genres'] = genres_df['genres'].str.strip()

# Change all genres to lowercase

genres_df['genres'] = genres_df['genres'].str.lower()
print(genres_df.head())

# Remove Null Values

genres_df = genres_df[genres_df['genres'].notna()]

print(genres_df['genres'].isna().sum()) # Verify null values were dropped 

genres_df = genres_df[genres_df['genres'].str.strip() != ' '] # This line removes any remaining whitespaces and makes sure to drop any null values generated after using .strip()


# SAVE TABLE TO SQL

# Create table manually to generate FK

data = list(genres_df.itertuples(index = False, name=None))


cur.execute("""
    CREATE TABLE IF NOT EXISTS genres ( 
            manga_id INTEGER,
            genres TEXT,
            FOREIGN KEY (manga_id) REFERENCES manga(manga_id),
            UNIQUE (manga_id, genres)
            );
""")


cur.executemany('INSERT OR REPLACE INTO genres (manga_id, genres) VALUES (?, ?)', data)
cur.execute('SELECT * FROM genres')
print(cur.fetchall())

conn.commit()
conn.close()




