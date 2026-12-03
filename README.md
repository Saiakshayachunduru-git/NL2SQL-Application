# Natural Language to SQL (NL2SQL) Application

An AI-powered application that converts natural language questions into SQL queries using Google's Gemini API. It enables users to interact with relational databases using everyday language instead of manually writing SQL statements.

## Overview

The project integrates Large Language Models (LLMs) with database connectivity to generate context-aware SQL queries, execute them, and retrieve actual database results.

## Key Features

- **Natural Language Processing:** Converts user questions into SQL queries using the Google Gemini API.
- **Automatic Schema Retrieval:** Reads database schema information to provide context for SQL generation.
- **SQL Query Generation:** Generates SQL queries based on user instructions and database structure.
- **Query Execution:** Executes generated SQL queries against SQLite databases and retrieves results.
- **Multiple Query Operations:** Supports testing of filtering, sorting, joins, and aggregate operations.

## Technology Stack

- **Programming Language:** Python
- **LLM Integration:** Google Gemini API, Google GenAI SDK
- **Database:** SQLite
- **Query Language:** SQL
- **Libraries:** Python-based database and environment management libraries

## Project Structure

```text
NL2SQL-Application/
│
├── main.py
├── llm.py
├── database.py
├── schema_reader.py
├── create_database.py
├── init_db.py
├── business.db
├── sales.db
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Saiakshayachunduru-git/NL2SQL-Application.git
```

### 2. Navigate to the Project Directory

```bash
cd NL2SQL-Application
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment on Windows:

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Gemini API Key

Create a `.env` file in the project root directory and add your API key:

```env
GEMINI_API_KEY=your_api_key_here
```

Replace the placeholder with your own Gemini API key. Never upload your actual API key to GitHub.

### 6. Run the Application

```bash
python main.py
```

## Learning Outcomes

- Practical implementation of LLM API integration.
- Understanding database schema retrieval and SQL generation.
- Working with Python database connectivity and SQL execution.
- Applying Generative AI to simplify database interactions.

## Future Enhancements

- Support for additional relational database systems.
- Improved SQL validation and error handling.
- Enhanced user interface and query history.
- Support for more complex natural language queries.

## Author

**Sai Akshaya Chunduru**

GitHub: [Saiakshayachunduru-git](https://github.com/Saiakshayachunduru-git)

---

*This project was developed as a hands-on implementation of Generative AI, Python, and database technologies.*
