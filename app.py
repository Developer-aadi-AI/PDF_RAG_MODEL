import streamlit as st
import requests

API = "http://127.0.0.1:8000"

st.set_page_config(page_title="PDF Chatbot")
st.title("📄 RAG PDF Chatbot")


with st.sidebar:
    st.header("Upload PDF")

    file = st.file_uploader("Choose a PDF", type="pdf")

    if st.button("Process PDF") and file:
        with st.spinner("Processing PDF..."):
            res = requests.post(
                f"{API}/upload",
                files={"file": (file.name, file.getvalue())}
            )

        if res.ok:
            st.success("PDF processed successfully")
        else:
            st.error("Upload failed")


if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if question := st.chat_input("Ask anything about your PDF"):

    st.session_state.messages.append(
        {"role": "user", "content": question}
    )

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            res = requests.post(
                f"{API}/ask",
                json={"question": question}
            )

            answer = res.json()["answer"] if res.ok else "Something went wrong."

        st.markdown(answer)

    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )