import streamlit as st
import pandas as pd

from chatbot import ask_chatbot

# Page configuration
st.set_page_config(
    page_title="Text-to-SQL Chatbot",
    page_icon="🤖",
    layout="wide"
)

# Application title
st.title("🤖 AI-Powered Text-to-SQL Chatbot")

st.write(
    "Ask questions about your database "
    "using simple English."
)

st.info(
    "Example: Show all CSE students "
    "who scored above 80 marks."
)

# User question
question = st.text_input(
    "Enter your question:"
)

# Submit question
if st.button("Generate Answer"):

    if question.strip():

        try:

            with st.spinner("Gemini is generating SQL..."):

                sql, columns, rows = ask_chatbot(question)

            # Display generated SQL
            st.subheader("Generated SQL")

            st.code(sql, language="sql")

            # Display database results
            st.subheader("Query Results")

            if rows:

                df = pd.DataFrame(
                    rows,
                    columns=columns
                )

                st.dataframe(
                    df,
                    use_container_width=True
                )

            else:

                st.info("No records found.")

        except Exception as error:

            st.error(f"Something went wrong: {error}")

    else:

        st.warning("Please enter a question.")
