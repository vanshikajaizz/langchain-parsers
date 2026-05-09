from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
# from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain.output_parsers import StructuredOutputParser, ResponseSchema

# load_dotenv()

llm=HuggingFaceEndpoint(
    repo_id="Qwen/Qwen2.5-7B-Instruct",
    task="text-generation",
    huggingfacehub_api_token="HUGGINGFACE_ACCESS_TOKEN"
)

model=ChatHuggingFace(llm=llm)

schema=[
    ResponseSchema(name='fact_1',description='A fact about the topic'),
    ResponseSchema(name='fact_2',description='A fact about the topic'),
    ResponseSchema(name='fact_3',description='A fact about the topic'),
]

parser=StructuredOutputParser.from_response_schemas(schema)
template=PromptTemplate(
    template="Give 3 lines about the {topic} \n {format_instructions}",
    input_variables=['topic'],
    partial_variables={'format_instructions':parser.get_format_instructions()}
)

# without chain 
prompt=template.invoke({'topic':'black-hole'})
result=model.invoke(prompt)
final_result=parser.parse(result.content)
print(final_result)

# with Chain 
chain=template |model | parser
result=chain.invoke({'topic':'black-hole'})
print(result)