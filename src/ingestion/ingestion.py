# 1. Load the pdf from data folder
# 2. Extract the text from the pdf (pypdf)
# 3. Split the text into chunks
    # 3.1 We can use a simple split method like splitting
    # 3.2 Follow proper chunking strategy
    # 3.3 chunk size = x tokens
    # 3.4 chunk overlap = y tokens 
# 4. Creating embeddings for the chunks 
    # 4.1 choose the embedding model (gemini-embedding-2-preview or gemini-embedding-001)
    # 4.2 choose the dimension of the embeddings 
    # 4.3 create the embeddings for each chunk 
# 5. Store the embeddings in a vector database 
    # 5.1 Our preferred vector db is pgvector
    # 5.2 we have to activate pgvector extension in our postgres database
    # 5.3 we have to create a table to store the embeddings 
    # 5.4 we have to insert the embeddings into the table with metadata

# from langchain_google_genai import GoogleGenerativeAIEmbeddings # uv add langchain-google-genai
# from langchain_postgres import PGVector # uv add langchain-postgres

from dotenv import load_dotenv # uv add python-dotenv
import os 
from langchain_community.document_loaders import PyPDFLoader #uv add langchain-community pypdf
from langchain_text_splitters import RecursiveCharacterTextSplitter
# from langchain_community.document_loaders import UnstructuredPDFLoader
from src.core.db import get_vector_store



load_dotenv()

PG_CONNECTION = os.getenv("PG_CONNECTION_STRING")

def ingest_pdf(file_path):
    """Ingest a PDF file and save it in vector database""" 
    # load the pdf from data folder 
    loader = PyPDFLoader(file_path)
    docs = loader.load() 
    print("Pages: " + str(len(docs)))

    # 2. enrich the document with metadata 
    for doc in docs:
        # add the file path, page number, and other relevant metadata to the document 
        doc.metadata.update({
            "source": file_path,
            "document_extension": "pdf",
            "page": doc.metadata.get("page", None),
            "category": "RIL",
            "last_updated": os.path.getmtime(file_path)
        })

    # 3. Split the text into chunks
    splitter = RecursiveCharacterTextSplitter(
        chunk_size = 1000, # character-based chunking
        chunk_overlap = 200 # overlap of 100 characters between chunks to 
    )

    chunks = splitter.split_documents(docs)
    print("Chunks: " + str(len(chunks)))

    # 4. create embedding 
    # embeddings =get_embeddings()
    
    # 5. store the embeddings in a vector database
    vector_store = get_vector_store(collection_name="hr_support_desk")
    vector_store.add_documents(chunks)

  
    print("Ingestion completed successfully!")

    
if __name__ == "__main__":
    ingest_pdf("data/RIL.pdf")

# $env:PYTHONPATH=".";uv run src/ingestion/ingestion.py to execute