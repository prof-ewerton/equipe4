import sqlite3
from pathlib import Path

db_path = Path(__file__).resolve().parent/"lehjmgus.db"

def get_db_connection():
    return sqlite3.connect(db_path)



