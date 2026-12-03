
import sqlite3
from llm import generate_sql

def get_schema():
    conn = sqlite3.connect("sales.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT sql
        FROM sqlite_master
        WHERE type = 'table'
        AND name NOT LIKE 'sqlite_%'
    """)

    schema = "\n".join(
        row[0] for row in cursor.fetchall() if row[0]
    )

    conn.close()
    return schema


def execute_query(sql):
    conn = sqlite3.connect("sales.db")
    cursor = conn.cursor()

    try:
        # Allow only read-only SELECT queries
        if not sql.strip().lower().startswith("select"):
            print("Only SELECT queries are allowed.")
            return

        cursor.execute(sql)

        if cursor.description is None:
            print("No results returned.")
            return

        columns = [col[0] for col in cursor.description]
        results = cursor.fetchall()

        print("\nQuery Results:")
        print("-" * 60)
        print(" | ".join(columns))
        print("-" * 60)

        for row in results:
            print(row)

        print(f"\nTotal records: {len(results)}")

    except sqlite3.Error as e:
        print("SQL Execution Error:", e)

    finally:
        conn.close()


if __name__ == "__main__":
    question = input("\nEnter your question: ")

    schema = get_schema()

    sql = generate_sql(question, schema)

    print("\nGenerated SQL:")
    print(sql)

    execute_query(sql)
