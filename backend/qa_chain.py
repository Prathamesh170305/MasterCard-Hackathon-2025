from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.chains import RetrievalQA
from langchain.prompts import PromptTemplate
from vector_storage import load_vectorstore
from config import GEMINI_MODEL_NAME

def get_gemini_llm():
    return ChatGoogleGenerativeAI(model=GEMINI_MODEL_NAME, temperature=0.3)

def create_qa_chain():
    vectorstore = load_vectorstore()
    retriever = vectorstore.as_retriever(search_kwargs={"k": 3})

    prompt_template = """
    You are a helpful AI assistant. Use the following context to answer the question.
    If the answer is not in the context, say "I don't know".

    Context: {context}
    Question: {question}
    Answer:
    """
    prompt = PromptTemplate(template=prompt_template, input_variables=["context", "question"])
    llm = get_gemini_llm()
    return RetrievalQA.from_chain_type(
        llm=llm,
        retriever=retriever,
        chain_type="stuff",
        chain_type_kwargs={"prompt": prompt}
    )

if __name__ == "__main__":
    qa_chain = create_qa_chain()
    answer = qa_chain.run("Example question about PDF content")
    print(answer)
