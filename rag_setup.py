import os

from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings


DOCUMENT_FOLDER = "documents"


documents = []

for file in os.listdir(DOCUMENT_FOLDER):
    if file.endswith(".txt"):
        loader = TextLoader(
    os.path.join(DOCUMENT_FOLDER, file),
    encoding="utf-8"
)
        documents.extend(loader.load())


splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)

docs = splitter.split_documents(documents)


embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)


vectorstore = Chroma.from_documents(
    documents=docs,
    embedding=embeddings,
    persist_directory="chroma_db"
)

print("RAG Database Created Successfully!")
print("Total Chunks:", len(docs))