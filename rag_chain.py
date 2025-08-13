from langchain.embeddings import OpenAIEmbeddings
from langchain.vectorstores import FAISS
from langchain.llms import OpenAI
from langchain.chains import RetrievalQA
from langchain.text_splitter import CharacterTextSplitter
from config import Config
from data import DocumentLoader

def build_rag_chain():
    splitter = CharacterTextSplitter(chunk_size=100, chunk_overlap=0)
    docs_split = []
    docs = DocumentLoader.get_docs()
    for doc in docs:
        docs_split.extend(splitter.split_documents([doc]))

    embeddings = OpenAIEmbeddings(
        openai_api_base=Config.OPENAI_API_BASE,
        # model=Config.EMBEDDING_MODEL,
        # openai_api_key=Config.OPENAI_API_KEY
    )
    db = FAISS.from_documents(docs_split, embeddings)

    llm = OpenAI(
        temperature=0,
        openai_api_base=Config.OPENAI_API_BASE,
        # model_name=Config.LLM_MODEL,
        # openai_api_key=Config.OPENAI_API_KEY
    )
    qa = RetrievalQA.from_chain_type(
        llm=llm,
        chain_type="stuff",
        retriever=db.as_retriever()
    )
    return qa

class RagQAService:
    _qa = None

    @classmethod
    def get_chain(cls):
        if cls._qa is None:
            cls._qa = build_rag_chain()
        return cls._qa