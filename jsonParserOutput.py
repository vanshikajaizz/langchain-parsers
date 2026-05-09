from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
# from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser,JsonOutputParser

# load_dotenv()

llm=HuggingFaceEndpoint(
    repo_id="Qwen/Qwen2.5-7B-Instruct",
    task="text-generation",
    huggingfacehub_api_token="HUGGINGFACE_ACCESS_TOKEN"
)

model=ChatHuggingFace(llm=llm)
parser=JsonOutputParser()
template=PromptTemplate(
    template='Give me the name, age  and city of a frictional person \n {format_instruction}',
    input_variables=[],
    partial_variables={'format_instruction': parser.get_format_instructions()}
)

# use this without chain
# prompt=template.format()
# print(prompt)


# result= model.invoke(prompt)
# final_result= parser.parse(result.content)
# print(final_result['name'])
# print(type(final_result))

# let use chain
chain=template | model |parser
result=chain.invoke({})
print(result)