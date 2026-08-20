import sqlite3

def get_connection():
    con = sqlite3.connect('tasks.db')
    con.row_factory = sqlite3.Row
    return con

def create_tables():
    con = get_connection()
    cr = con.cursor()

    cr.execute('''
    CREATE TABLE IF NOT EXISTS tasks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        description TEXT,
        completed INTEGER DEFAULT 0 
        )

 ''')

    con.commit()
    con.close()

    
