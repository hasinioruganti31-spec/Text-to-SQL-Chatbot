# Text-to-SQL-Chatbot
An AI-powered Text-to-SQL Chatbot that converts natural language questions into SQL queries using Google Gemini API and retrieves results from an SQLite database through an interactive Streamlit interface.
Text-to-SQL Chatbot 🤖

Project Overview

The Text-to-SQL Chatbot is an AI-powered application that allows users to interact with a database using simple English questions instead of writing SQL queries manually.

It uses the Google Gemini API to understand user questions and generate SQL queries. These queries are executed on an SQLite database, and the results are displayed through an interactive Streamlit interface.

Features

- Converts natural language questions into SQL queries.
- Uses Google Gemini API for AI-powered query generation.
- Connects to an SQLite database.
- Retrieves student records from the database.
- Displays query results in an interactive interface.
- Validates SQL queries before execution.

Technologies Used

- Python
- Google Gemini API
- SQLite
- Streamlit
- Pandas
- Python-dotenv

Project Architecture

User Question → Streamlit Interface → Python Chatbot Logic → Gemini API → SQL Query → SQLite Database → Query Results

Project Structure

Text_to_chatbot/
│
├── app.py
├── chatbot.py
├── database.py
├── db_setup.py
├── sql_validator.py
├── chatbot.db
├── requirements.txt
├── .env
└── .gitignore

Installation and Execution

1. Clone the repository:

git clone YOUR_GITHUB_REPOSITORY_URL

2. Navigate to the project folder:

cd Text_to_chatbot

3. Create a virtual environment:

python -m venv venv

4. Activate the virtual environment:

venv\Scripts\activate

5. Install dependencies:

pip install -r requirements.txt

6. Configure your Gemini API key in the ".env" file:

GEMINI_API_KEY=your_gemini_api_key

7. Set up the database:

python db_setup.py

8. Run the application:

streamlit run app.py

Example Questions

- Show all students.
- Display students who scored more than 80 marks.
- Show all students from Hyderabad.
- Find the average marks of students.

Learning Outcomes

Through this project, I learned about:

- Integrating an LLM API into a Python application.
- Converting natural language into SQL queries.
- Working with SQLite databases.
- Building interactive applications using Streamlit.
- Python database connectivity and SQL query validation.

Author

Hasini Oruganti

B.Tech Student | AI & Machine Learning Enthusiast
