import sqlite3
from pathlib import Path

path_db = Path(__file__).resolve().parent/"lehjmgus.db"

def get_db_connection():
    return sqlite3.connect(path_db)
  
