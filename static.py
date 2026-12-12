import streamlit as st
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()

st.header("Research Tool")

user_input = st.text_input("Enter your prompt")

if st.button("Summarize"):
    if not user_input.strip():
        st.warning("Please enter a prompt first.")
    else:
        try:
            llm = ChatOpenAI(model="gpt-4o-mini")
            with st.spinner("Summarizing..."):
                result = llm.invoke(user_input)
            st.write(result.content)
        except Exception as e:
            st.error(f"Error: {e}")
