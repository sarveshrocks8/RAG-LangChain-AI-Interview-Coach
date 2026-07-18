#from langchain_classic.chains import ConversationalRetrievalChain
#from langchain_classic.memory import ConversationBufferMemory
from dotenv import load_dotenv
load_dotenv()
 
from langchain_groq import ChatGroq
import os


def build_interview_chain():
    llm = ChatGroq(
        model="llama-3.1-8b-instant",  # best quality
        temperature=0.4,
        groq_api_key=os.getenv("GROQ_API_KEY")
    )

    # memory = ConversationBufferMemory(
    #     memory_key="chat_history",
    #     return_messages=True
    # )

    # chain = ConversationalRetrievalChain.from_llm(
    #     llm=llm,
    #     retriever=vector_db.as_retriever(),
    #     memory=memory
    # )
    # return chain
    return llm