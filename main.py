import os
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate

from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import CharacterTextSplitter
from langchain_pinecone import PineconeVectorStore
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain import hub
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain.chains.retrieval import create_retrieval_chain


load_dotenv()

embeddings = OpenAIEmbeddings()
llm = ChatOpenAI()

query = "What is Pinecone"

if __name__ == "__main__": 
    print("Retrieving...")

    chain = PromptTemplate.from_template(template=query) | llm 
    result = chain.invoke(input={})

vectorstore = PineconeVectorStore(index_name=os.environ["INDEX_NAME"], embedding=embeddings)

retrieval_qa_chat_prompt = hub.pull("langchain-ai/retrieval-qa-chat")
combine_docs_chain = create_stuff_documents_chain(llm=llm, prompt=retrieval_qa_chat_prompt)
retrieval_chain = create_retrieval_chain(retriever=vectorstore.as_retriever(), combine_docs_chain=combine_docs_chain)

result = retrieval_chain.invoke(input={"input": query})
print(result)



