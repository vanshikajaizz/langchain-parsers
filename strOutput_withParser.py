from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
# from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

# load_dotenv()

llm=HuggingFaceEndpoint(
    repo_id="Qwen/Qwen2.5-7B-Instruct",
    task="text-generation",
    huggingfacehub_api_token="HUGGINGFACE_ACCESS_TOKEN"
)

model=ChatHuggingFace(llm=llm)

# 1st prompt->detailed report
template1= PromptTemplate(
    template='Write a detailed report on the following report on {topic}',
    input_variables=['topic']
)
template2=PromptTemplate(
    template='Summarize the topic in 5 Lines text. /n {text}',
    input_variables=['text']
)

parser=StrOutputParser()
chain= template1 | model |parser | template2 |model | parser
result=chain.invoke({'topic': 'black-hole'})
print(result)