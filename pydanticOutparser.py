from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
# from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel, Field


llm=HuggingFaceEndpoint(
    repo_id="Qwen/Qwen2.5-7B-Instruct",
    task="text-generation",
    huggingfacehub_api_token="HUGGINGFACE_ACCESS_TOKEN"
)

model=ChatHuggingFace(llm=llm)

class person(BaseModel):
    name: str= Field(description="The name of the person")
    age : int= Field(gt=18, description="The age of the person")
    city: str= Field(description="The name of the city the person belongs to")

parser= PydanticOutputParser(pydantic_object= person)
template=PromptTemplate(
    template="Give me the name, age and city of a frictional {place} person \n {format_instruction}",
    input_variables=['place'],
    partial_variables={'format_instruction':parser.get_format_instructions()}
)
# WITHOUT CHAIN 
# prompt=template.invoke({'place': 'indian'})
# result=model.invoke(prompt)
# final_result=parser.parse(result.content)
# print(final_result)

# WITH CHAIN
chain=template | model | parser
result= chain.invoke({'place': 'America'})
print(result)