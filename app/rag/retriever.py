from langchain.embeddings import OpenAIEmbeddings
from langchain.vectorstores import FAISS
from langchain.text_splitter import CharacterTextSplitter
from langchain.document_loaders import TextLoader
import os

def load_documents(folder_path="uploaded_docs"):
    docs = []
    for filename in os.listdir(folder_path):
        if filename.endswith(".txt"):
            path = os.path.join(folder_path, filename)
            loader = TextLoader(path)
            docs.extend(loader.load())
    return docs

def build_vectorstore(docs):
    if not docs:
        print("⚠️ No documents found. Vectorstore is empty.")
        return None

    text_splitter = CharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    chunks = text_splitter.split_documents(docs)
    if not chunks:
        print("⚠️ Document chunks are empty.")
        return None

    embeddings = OpenAIEmbeddings()
    return FAISS.from_documents(chunks, embeddings)

def retrieve_context(vectorstore, query, k=2):
    if vectorstore is None:
        return "No context available."
    results = vectorstore.similarity_search(query, k=k)
    return "\n".join([doc.page_content for doc in results])
