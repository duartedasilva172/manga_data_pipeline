import sqlite3
import pandas as pd
import random
import os 



# Paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "..", "data", "manga.csv")
DB_PATH = os.path.join(BASE_DIR, "..", "db", "manga.db")

print("Resolved Path:", os.path.abspath(DATA_PATH))
print("File exists?", os.path.exists(DATA_PATH))


# Load CSV

manga_df = pd.read_csv(DATA_PATH)
print(manga_df.columns)
print(manga_df.info())
print(manga_df.describe(include='all'))

# Drop Unnecessary Columns

columns_to_drop = ['title_japanese', 'title_synonyms', 'title_english', 'url', 'main_picture', 'background', 'synopsis', 'serializations',
                                                'updated_at', 'created_at_before', 'approved', 'sfw', 'real_start_date', 'real_end_date']

clean_df = manga_df.drop(columns=columns_to_drop).copy()
# Overview data

print(clean_df.head())
print(clean_df.columns)
# Convert columns to proper types

clean_df['score'] = pd.to_numeric(clean_df['score'], errors='coerce')
clean_df['members'] = pd.to_numeric(clean_df['members'], errors='coerce')
clean_df['favorites'] = pd.to_numeric(clean_df['favorites'], errors='coerce')
clean_df['start_date'] = pd.to_datetime(clean_df['start_date'], errors='coerce')
clean_df['end_date'] = pd.to_datetime(clean_df['end_date'], errors='coerce')


# Fill missing scores  with average or a placeholder
clean_df['score'] = clean_df['score'].fillna(clean_df['score'].mean())

# Replace null demographics with "Not Recorded"
clean_df['demographics'] = clean_df['demographics'].fillna('Not recorded')

# Show Cleaned Data
print("Cleaned columns:", clean_df.columns)
print(clean_df.dtypes)
print(clean_df.head())

# Verify Null values were fixed
print(clean_df['score'].isna().sum())

# Create database connection

conn = sqlite3.connect(DB_PATH)
cur = conn.cursor()

cur.execute("""
            CREATE TABLE IF NOT EXISTS manga(
            manga_id INTEGER PRIMARY KEY,
            title TEXT,
            type TEXT,
            score REAL,
            scored_by INTEGER,
            status TEXT,
            volumes REAL,
            chapters REAL,
            start_date TEXT,
            end_date TEXT,
            members INTEGER,
            favorites INTEGER,
            genres TEXT,
            themes TEXT,
            demographics TEXT,
            authors TEXT
            );
            """)

clean_df.to_sql("manga", conn, if_exists="replace", index=False)
cur.execute("SELECT * FROM manga")
print(cur.fetchall())

conn.commit()
conn.close()
