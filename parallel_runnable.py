from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel,RunnableSequence
from dotenv import load_dotenv

load_dotenv()

llm = ChatGroq(model="openai/gpt-oss-120b")

prompt1 = PromptTemplate(
    input_variables=["topic"],
    template="write a tweet about {topic}"
)

prompt2 = PromptTemplate(
    input_variables=["topic"],
    template="write a instagram post about {topic}"
)

parser = StrOutputParser()

parallel_runnable = RunnableParallel({
    "tweet": RunnableSequence(prompt1,llm,parser),
    "instagram": RunnableSequence(prompt2,llm,parser)
})

response = parallel_runnable.invoke({"topic": "AI"})

print(response["tweet"])
print(response["instagram"])

