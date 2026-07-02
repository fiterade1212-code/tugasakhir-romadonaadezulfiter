import sqlite3
import pandas as pd
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "data", "campus.db")

conn = sqlite3.connect(DB_PATH)

df = pd.read_sql_query("SELECT * FROM faq", conn)

print("="*50)
print("EVALUASI DATASET FAQ")
print("="*50)

print("Jumlah FAQ :", len(df))
print("Kategori :", df["category"].nunique())

print("\nJumlah tiap kategori")

print(df["category"].value_counts())

conn.close()