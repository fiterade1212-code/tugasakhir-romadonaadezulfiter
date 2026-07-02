import sqlite3
import pandas as pd

conn = sqlite3.connect("data/campus.db")

conn.execute("DELETE FROM faq")
conn.execute("DELETE FROM sqlite_sequence WHERE name='faq'")
conn.commit()

df = pd.read_csv("data/faq.csv")

if "id" in df.columns:
    df = df.drop(columns=["id"])

df.to_sql("faq", conn, if_exists="append", index=False)

conn.close()

print("Import selesai.")