import sqlite3
import ast
import pandas as pd
import os

# Create Paths

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "..","db", "manga.db")

# Create database connection

conn = sqlite3.connect(DB_PATH)
cur = conn.cursor()

# Check table schema

cur.execute("SELECT authors FROM manga LIMIT 10")
print(cur.fetchall())

# Read SQL table into dataframe with Pandas

authors_raw = pd.read_sql("SELECT authors, manga_id FROM manga", conn)
print(authors_raw.dtypes)

# Turn authors column into list data type

authors_raw['authors'] = authors_raw['authors'].apply(lambda x: ast.literal_eval(x) if pd.notnull(x) else [])
print("Author's Dataframe:", authors_raw.head())

# Perform Data cleaning

def clean_author_dicts(author_list):
    if isinstance(author_list, list):
        for author in author_list:
            if isinstance(author, dict):
                if 'first_name' in author and isinstance(author['first_name'], str):
                    author['first_name'] = author['first_name'].strip()
                if 'last_name' in author and isinstance(author['last_name'], str):
                    author['last_name'] = author['last_name'].strip()
    return author_list

authors_raw['authors'] = authors_raw['authors'].apply(clean_author_dicts)

# Drop rows with empty lists 

authors_raw = authors_raw[authors_raw['authors'].map(lambda x: isinstance(x, list) and len(x) > 0)]

# NORMALIZE AUTHORS

authors_raw = authors_raw.explode('authors') 
print(authors_raw['authors'].head())

# Use Pandas json_normalize() to turn dictionaries into a new dataframe

author_details = pd.json_normalize(authors_raw['authors'])

# Check for whitespaces and null values

print("WHITESPACES:",author_details['first_name'].apply(lambda x: f" '{x}'" if isinstance(x, str) else x).head(10))
print("NULLS:", author_details['first_name'].isna().sum())

print(author_details.head())

# Concatenate manga_id to the newly created dataframe

authors_df = pd.concat([authors_raw['manga_id'].reset_index(drop=True), author_details], axis=1)
print(authors_df.head())

# Remove Null values

authors_df = authors_df[
    authors_df['first_name'].str.strip().astype(bool) &
    authors_df['last_name'].str.strip().astype(bool)
]

print(authors_df.isna().sum())

# Prepare data for database insertion

data = list(authors_df.itertuples(index=False, name=None))

# Create SQL table 

cur.execute("""
            CREATE TABLE IF NOT EXISTS authors(
            manga_id INTEGER,
            id INTEGER,
            first_name TEXT,
            last_name TEXT,
            role TEXT,
            PRIMARY KEY (manga_id, id),
            FOREIGN KEY (manga_id) REFERENCES manga(manga_id)
            );
            """)

cur.executemany("INSERT OR REPLACE INTO authors (manga_id, id, first_name, last_name, role) VALUES (?, ?, ?, ?, ?)", data)

cur.execute("SELECT * FROM authors LIMIT 10")
print("CURRENT", cur.fetchall())

# Save to database & close connection

conn.commit()
conn.close()


