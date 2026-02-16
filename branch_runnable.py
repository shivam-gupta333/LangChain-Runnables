from langchain_core.runnables import RunnableBranch,RunnableSequence,RunnablePassthrough
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

load_dotenv()

llm = ChatGroq(model="llama-3.3-70b-versatile")

prompt = PromptTemplate(
    input_variables=["topic"],
    template="write a report on {topic}"
)

summary_prompt = PromptTemplate(
    input_variables=["report"],
    template="summarize the {report}"
)

parser = StrOutputParser()

report_generator_chain = RunnableSequence(prompt,llm,parser)

condition_chain = RunnableBranch(
    (lambda x: len(x.split()) > 200 ,RunnableSequence(summary_prompt,llm,parser)),
    RunnablePassthrough()
)

final_chain = RunnableSequence(
    report_generator_chain,
    condition_chain
)

response = final_chain.invoke({"topic": "AI"})

print(response)