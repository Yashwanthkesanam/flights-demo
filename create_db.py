# create_db.py
import sqlite3
import os
import sys

LOCAL_SQL = 'flights.sql'
UPLOADED_SQL = '/mnt/data/db_schema.sql'
DB_FILE = 'flights.db'

def find_sql_file():
    if os.path.exists(UPLOADED_SQL):
        print(f"Using uploaded SQL: {UPLOADED_SQL}")
        return UPLOADED_SQL
    if os.path.exists(LOCAL_SQL):
        print(f"Using local SQL: {LOCAL_SQL}")
        return LOCAL_SQL
    print("No SQL seed found. Place flights.sql in the project root or upload db_schema.sql to /mnt/data/")
    sys.exit(1)

def create_db(sql_file):
    if os.path.exists(DB_FILE):
        print(f"{DB_FILE} exists — removing for a fresh seed.")
        os.remove(DB_FILE)
    with sqlite3.connect(DB_FILE) as conn:
        with open(sql_file, 'r', encoding='utf-8') as f:
            sql = f.read()
        conn.executescript(sql)
    print(f"Created {DB_FILE} from {sql_file}")

if __name__ == "__main__":
    sql = find_sql_file()
    create_db(sql)
