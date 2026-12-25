import sqlite3
from pathlib import Path
from datetime import datetime
DB=Path("outputs/forensicsketch.db")
def save_case(case_id,prompt,image_path,attrs=""):
    DB.parent.mkdir(exist_ok=True)
    con=sqlite3.connect(DB)
    con.execute('CREATE TABLE IF NOT EXISTS cases(id INTEGER PRIMARY KEY,case_id TEXT,prompt TEXT,attrs TEXT,image_path TEXT,created_at TEXT)')
    con.execute('INSERT INTO cases(case_id,prompt,attrs,image_path,created_at) VALUES(?,?,?,?,?)',(case_id,prompt,attrs,str(image_path),datetime.now().isoformat()))
    con.commit(); con.close()
