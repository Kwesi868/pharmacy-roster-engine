import pandas as pd
import openpyxl
from pathlib import Path
import sqlite3


path_=Path(r"C:\Users\chron\Dev\projects\pharmacy-roster-engine\data\raw\Staff_masterSTAD.xlsx"
)
df=pd.read_excel(path_)
mask=df["Staff_id"].isna()
df["Staff_id"]=[f"STF-{n:03d}" for n in range(1, mask.sum() + 1)]
#print(df.describe) 
print(df["role"].value_counts())
print("Missing Staff_id:", df["Staff_id"].isna().sum())
print("Unique Staff_id:", df["Staff_id"].nunique())

#database test

db_path = Path(r"C:\Users\chron\Dev\projects\pharmacy-roster-engine\data\processed\roster_engine.sqlite")
db_path.parent.mkdir(parents=True, exist_ok=True)

conn = sqlite3.connect(str(db_path))
conn.execute("""
CREATE TABLE IF NOT EXISTS staff (
    staff_id TEXT PRIMARY KEY,
    first_name TEXT NOT NULL,
    last_name TEXT NOT NULL,
    role TEXT NOT NULL,
    active INTEGER NOT NULL DEFAULT 1
)
""")
conn.commit()
rows=conn.execute("""
SELECT * FROM sqlite_master WHERE type='table'

""").fetchall()

print("Table: ", rows)





