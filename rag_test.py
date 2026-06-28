from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

# Load the SAME embedding model used in rag_setup.py and final_customer_support.py
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# Load existing Chroma DB
db = Chroma(
    persist_directory="chroma_db",
    embedding_function=embeddings
)

retriever = db.as_retriever(search_kwargs={"k": 2})

query = "What are your pricing plans?"

docs = retriever.invoke(query)

print("\nRetrieved Documents:\n")

for i, doc in enumerate(docs, start=1):
    print(f"Document {i}")
    print("-" * 40)
    print(doc.page_content)
    print()