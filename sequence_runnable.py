from langchain_core.runnables import RunnableSequence
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

load_dotenv()

llm = ChatGroq(model="openai/gpt-oss-120b")

prompt1 = PromptTemplate(
    input_variables=["topic"],
    template="write a joke about the {topic}"
)

prompt2 = PromptTemplate(
    input_variables=["joke"],
    template="explain the {joke} in a simple way"
)

parser = StrOutputParser()

sequence = RunnableSequence(prompt1,llm,prompt2,llm,parser)

response = sequence.invoke({"topic": "cats"})

print(response) 