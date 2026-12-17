# RAG-Based PDF Chatbot

A Retrieval-Augmented Generation (RAG) chatbot that allows users to upload PDF documents and ask questions based on their content.

## Features

- PDF uploading and text extraction
- Document chunking and embedding generation
- Persistent vector storage using ChromaDB
- Semantic similarity search
- Context-based answer generation using Gemini
- FastAPI backend with Pydantic validation
- Interactive Streamlit chatbot interface

## Tech Stack

Python, FastAPI, LangChain, ChromaDB, Google Gemini, Streamlit, PyPDF and Pydantic.

## Architecture

PDF Upload → Text Extraction → Chunking → Embeddings → ChromaDB → Similarity Search → Gemini LLM → Answer

## Installation

1. Clone the repository.
2. Create and activate a virtual environment.
3. Install dependencies using `pip install -r requirements.txt`.
4. Create a `.env` file and add `GOOGLE_API_KEY=your_api_key`.

## Running the Application

Start the FastAPI backend:

`uvicorn main:app --reload`

Start the Streamlit frontend in a separate terminal:

`streamlit run app.py`

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | API status |
| POST | /upload | Upload and process PDF |
| POST | /ask | Generate answers |

API documentation: http://127.0.0.1:8000/docs

## Limitations

- Designed for single-user local usage.
- All uploaded PDFs share a single ChromaDB collection.
- Chat history is displayed but not used as conversational memory.