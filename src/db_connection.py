import sqlite3
import os

def get_connection():
    current_dir = os.path.dirname(os.path.abspath(__file__))
    base_dir = os.path.dirname(current_dir)    
    db_file = os.path.join(base_dir, 'warehouse.db')
    try:
        conn = sqlite3.connect(db_file)
        conn.row_factory = sqlite3.Row
        print("Connection to database successful")
        return conn
    except sqlite3.Error as e:
        print(f"Error connecting to database:{e}")
        return None
if __name__=="__main__":
    get_connection()