from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_chroma import Chroma
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

embeddings = GoogleGenerativeAIEmbeddings(
    model="models/gemini-embedding-001"
)

db = Chroma(
    collection_name="pdf_documents",
    embedding_function=embeddings,
    persist_directory="./chroma_db"
)

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash")

def process_pdf(file_path):
    loader = PyPDFLoader(file_path)
    docs = loader.load()

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    chunks = splitter.split_documents(docs)
    db.add_documents(chunks)

    return len(chunks)

def ask_question(question):
    docs = db.similarity_search(question, k=4)

    context = "\n\n".join(doc.page_content for doc in docs)

    prompt = f"""
    Answer the question using only the given context.
    If the answer is unavailable, say you don't know.

    Format the answer using Markdown:
    - Use headings where necessary.
    - Use bullet points for lists.
    - Use bold text for important terms.
    - Use proper paragraphs.
    - Do not return JSON or raw objects.

    Context: {context}

    Question: {question}
    """

    response = llm.invoke(prompt)

    return response.text




if __name__ == "__main__":
    while True:
        question = input("Ask: ")

        if question.lower() == "exit":
            break

        print(ask_question(question))