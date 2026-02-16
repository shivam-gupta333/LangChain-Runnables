from langchain_core.runnables import RunnablePassthrough,RunnableSequence,RunnableParallel
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

load_dotenv()

llm = ChatGroq(model="openai/gpt-oss-120b")

prompt1 = PromptTemplate(
    input_variables=["topic"],
    template="write a joke about {topic}"
)

prompt2 = PromptTemplate(
    input_variables=["joke"],
    template="explain the {joke} in a simple way"
)

parser = StrOutputParser()

joke_generator_chain=RunnableSequence(prompt1,llm,parser)

parallel_chain = RunnableParallel({
    "joke": RunnablePassthrough(),
    "explanation": RunnableSequence(prompt2,llm,parser)
})

chain = RunnableSequence(
    joke_generator_chain,
    parallel_chain
)

response = chain.invoke({"topic": "cats"})

print(response)