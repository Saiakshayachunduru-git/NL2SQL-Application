
import sqlite3

def get_connection():
    connection = sqlite3.connect("business.db")
    return connection

# Test database connection
if __name__ == "__main__":
    conn = get_connection()
    print("Database connected successfully!")
    conn.close()
