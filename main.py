from langchain_ollama.llms import OllamaLLM  
from langchain_core.prompts import ChatPromptTemplate
from vector import retriever

model = OllamaLLM(model="llama3.2")

template = """
You are an expert in answering questions about the pizza restaurant business.

Here are some relevant reviews: {reviews}

Here is a question about the pizza restaurant business: {question}
"""

prompt = ChatPromptTemplate.from_messages([
    ("system", template)
])

chain = prompt | model

while True:
    print("\n\n----------------------------------------------------")
    question=input("Ask a question(q to quit): ")
    print("\n\n")
    if question == "q":
        break
    reviews = retriever.invoke(question)
    result = chain.invoke({
        "reviews": reviews,
        "question": question
    })

    print(result)