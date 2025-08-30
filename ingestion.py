import os 
from dotenv import load_dotenv

from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import CharacterTextSplitter
from langchain_pinecone import PineconeVectorStore
from langchain_openai import OpenAIEmbeddings





load_dotenv()


if __name__ == "__main__":
    print("Environment variables loaded:")

loader = TextLoader("/Users/lucaswiedemer/udemyrag/mediumblog.txt")
document = loader.load()
print("Document loaded.")       

text_splitter = CharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
texts = text_splitter.split_documents(document)
print(f"Document split into {len(texts)} chunks.")

embeddings = OpenAIEmbeddings(openai_api_type=os.getenv("OPENAI_API_TYPE"))

print("Ingesting")

PineconeVectorStore.from_documents(texts, embeddings, index_name=os.getenv("INDEX_NAME"))



