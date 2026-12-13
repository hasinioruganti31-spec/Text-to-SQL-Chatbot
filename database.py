import sqlite3
from pathlib import Path

# Get the project folder location
BASE_DIR = Path(__file__).resolve().parent

# Database file location
DB_PATH = BASE_DIR / "chatbot.db"


# Connect to database
def get_connection():

    conn = sqlite3.connect(DB_PATH)

    return conn


# Get database schema
def get_schema():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""
        SELECT name
        FROM sqlite_master
        WHERE type = 'table'
        AND name NOT LIKE 'sqlite_%'
    """)

    tables = cursor.fetchall()

    schema = ""

    for table in tables:

        table_name = table[0]

        cursor.execute(
            f"PRAGMA table_info('{table_name}')"
        )

        columns = cursor.fetchall()

        schema += f"\nTable: {table_name}\n"

        for column in columns:

            column_name = column[1]
            data_type = column[2]

            schema += f"{column_name} ({data_type}), "

        schema += "\n"

    conn.close()

    return schema
