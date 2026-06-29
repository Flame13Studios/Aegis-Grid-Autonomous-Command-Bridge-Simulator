import sqlite3

class SaveSystem:
    def __init__(self):
        self.conn = sqlite3.connect('aegis_save.db', check_same_thread=False)
        self.conn.execute('''CREATE TABLE IF NOT EXISTS player 
                             (id INTEGER PRIMARY KEY, state TEXT, credits REAL, metal INTEGER, lumber INTEGER, heat TEXT)''')
        self.conn.commit()

    def save_game(self, state, data):
        try:
            self.conn.execute("INSERT OR REPLACE INTO player VALUES (1, ?, ?, ?, ?, ?)",
                              (state.name, data['Credits'], data['Metal'], data['Lumber'], data['Heat']))
            self.conn.commit()
        except sqlite3.OperationalError:
            pass