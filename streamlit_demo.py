from langchain_openai import ChatOpenAI
import streamlit as st


st.title("Ask anything ")

with st.sidebar:
    st.title("Provide your API Key")
    OPENAI_API_KEY = st.text_input("OPENAI API KEY",type="password")
if not OPENAI_API_KEY:
    st.info("Enter your OpenAI API KEY to continue")
    st.stop()

llm=ChatOpenAI(model="gpt-4.1-mini", api_key=OPENAI_API_KEY)


question=st.text_input("Enter the question: ")

if question:
    response=llm.invoke(question)
    st.write(response.content)