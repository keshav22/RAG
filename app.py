from src.data_loader import load_all_documents
from src.embedding import EmbeddingManager
from src.vector_store import VectorStore
from src.search import RAGRetriever
import argparse
import os
from langchain_groq import ChatGroq
import os
from pydantic import SecretStr
import sys
from dotenv import load_dotenv

load_dotenv()

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Process user inputs.")
    parser.add_argument("--query", type=str, default="")
    
    args = parser.parse_args()
    
    if args.query:
        if not os.path.isdir("./vector_store_modular"):
            print(f"Vector DB not found run the file without --query to create the store first")
            sys.exit()
    
    docs = load_all_documents("data")
    
    embedding_manager = EmbeddingManager()
    vector_store = VectorStore()
    
    if not args.query:
        chunks = embedding_manager.split_documents(docs)
        texts = [doc.page_content for doc in chunks]
        vectors = embedding_manager.generate_embeddings(texts)
        vector_store.add_documents(chunks, vectors)
        
        print("Docs loaded, Embedding created and Stored in Vector DB")
        sys.exit()
    
    api_key = os.getenv("GROQ_API_KEY")
    
    if api_key == None:
        raise Exception("GROQ API key not found")
    
    llm=ChatGroq(api_key=SecretStr(api_key), model="openai/gpt-oss-20b", temperature=0.1, max_tokens=1024)
    
    rag_retriever = RAGRetriever(vector_store, embedding_manager)
    
    retrieved_docs = rag_retriever.retrieve(args.query)
    
    output = rag_retriever.rag_advanced(args.query, llm)
    
    print(output)