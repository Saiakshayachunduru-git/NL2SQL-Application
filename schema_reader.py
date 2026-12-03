
import sqlite3

def get_database_schema():
    conn = sqlite3.connect("business.db")
    cursor = conn.cursor()

    tables = cursor.execute("""
        SELECT name
        FROM sqlite_master
        WHERE type = 'table'
        AND name NOT LIKE 'sqlite_%'
    """).fetchall()

    schema = ""

    for (table_name,) in tables:
        columns = cursor.execute(
            f"PRAGMA table_info({table_name})"
        ).fetchall()

        schema += f"\nTable: {table_name}\n"

        for column in columns:
            column_name = column[1]
            column_type = column[2]

            schema += f"- {column_name} ({column_type})\n"

    conn.close()
    return schema


if __name__ == "__main__":
    print(get_database_schema())
