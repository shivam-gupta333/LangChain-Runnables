from langchain_core.runnables import RunnableLambda,RunnableSequence,RunnableParallel,RunnablePassthrough
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

load_dotenv()

llm = ChatGroq(model="openai/gpt-oss-120b")

prompt = PromptTemplate(
    input_variables=["topic"],
    template="write a tweet about {topic}"
)

parser = StrOutputParser()

joke_generator_chain = RunnableSequence(prompt,llm,parser)

parallel_chain = RunnableParallel({
    "tweet": RunnablePassthrough(),
    "no_of_words": RunnableLambda(lambda x: len(x.split()))
})

final_chain = RunnableSequence(
    joke_generator_chain,
    parallel_chain
)

response = final_chain.invoke({"topic": "AI"})

print(response)