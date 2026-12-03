
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("Gemini API key not found in .env file")

client = genai.Client(api_key=API_KEY)


def generate_sql(question, schema):
    prompt = f"""
You are an expert SQLite SQL developer.

Convert the user's question into a valid SQLite SELECT query.

DATABASE SCHEMA:
{schema}

USER QUESTION:
{question}

Rules:
1. Generate only SELECT queries.
2. Use only existing tables and columns.
3. Use correct JOIN conditions.
4. Never generate INSERT, UPDATE, DELETE or DROP.
5. Return only SQL, without Markdown formatting.
6. Limit results to 100 rows.

Return the SQL query only.
"""

    response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=prompt
)

    return response.text.strip()


if __name__ == "__main__":
    from schema_reader import get_database_schema

    schema = get_database_schema()
    question = "Which 5 customers have placed the most orders?"

    sql = generate_sql(question, schema)

    print("\nGenerated SQL:")
    print(sql)
