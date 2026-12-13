import os
import re

from google import genai
from dotenv import load_dotenv

from database import get_schema, DB_PATH
from sql_validator import execute_sql

# Load environment variables
load_dotenv()

# Get Gemini API key
API_KEY = os.getenv("GEMINI_API_KEY")

# Get model name from environment
MODEL = os.getenv("GEMINI_MODEL", "gemini-3.8-flash")


# Initialize Gemini client
def get_gemini_client():

    if not API_KEY or API_KEY == "paste_your_api_key_here":
        raise ValueError("Please add your Gemini API key in .env")

    return genai.Client(api_key=API_KEY)


# Generate SQL using Gemini
def generate_sql(question):

    schema = get_schema()

    client = get_gemini_client()

    prompt = f"""
    You are an expert SQLite Text-to-SQL assistant.

    DATABASE SCHEMA:
    {schema}

    USER QUESTION:
    {question}

    INSTRUCTIONS:
    1. Generate only one SQLite SELECT query.
    2. Use only existing tables and columns.
    3. Never generate INSERT, UPDATE, DELETE or DROP.
    4. Never generate ALTER or CREATE statements.
    5. Do not generate explanations.
    6. Return only SQL query.
    """

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    sql = response.text.strip()

    # Remove Markdown SQL formatting if present
    sql = re.sub(
        r"^```(?:sql)?\s*",
        "",
        sql,
        flags=re.IGNORECASE
    )

    sql = re.sub(r"\s*```$", "", sql)

    return sql.strip()


# Main chatbot function
def ask_chatbot(question):

    # Generate SQL
    sql = generate_sql(question)

    # Execute generated SQL
    columns, rows = execute_sql(sql, DB_PATH)

    return sql, columns, rows
