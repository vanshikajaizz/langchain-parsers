# LangChain Output Parsers 🚀

## What is a Parser?
When we ask a question to an LLM (Large Language Model), it returns a response as plain text.
But in real applications, we need the output in a specific format like JSON, dictionary, or a Python object.
This is where **Output Parsers** come in!

> A Parser takes the raw text output from an LLM and converts it into a structured, usable format.

---

## Why do we need Parsers?
- LLMs return plain text by default
- Real applications need structured data
- Parsers make LLM output clean and easy to use
- They reduce errors caused by unstructured text

---

## Parsers Covered

### 1. StrOutputParser
- Simplest parser in LangChain
- Converts LLM output into a plain string
- Best for simple use cases

### 2. JsonOutputParser
- Parses LLM output into JSON or dictionary format
- Best for semi structured data

### 3. StructuredOutputParser
- Uses ResponseSchema to define expected fields
- Returns output as a structured dictionary

### 4. PydanticOutputParser
- Most powerful and strict parser
- Uses Pydantic BaseModel for type validation
- Best for production level applications

---

## What is a Chain?
A Chain connects multiple components together in a pipeline.

### With Chain
```python
chain = prompt | model | parser
result = chain.invoke({'topic': 'black hole'})
```

### Without Chain
```python
prompt = template.invoke({'topic': 'black hole'})
result = model.invoke(prompt)
final_result = parser.parse(result.content)
```

---

## Tech Stack
- Python 3.11
- LangChain
- LangChain HuggingFace
- Model: Qwen/Qwen2.5-7B-Instruct

---

## Installation
```bash
pip install langchain langchain-huggingface
```

---

## How to Run
1. Clone this repo
2. Install dependencies
3. Add your HuggingFace token in the code
4. Run any file

```bash
python structuredOutputParser.py
python jsonParserOutput.py
python pydanticOutparser.py
python strOutput_withParser.py
python strOutput_withoutParser.py
```

---

`````
## Project Structure
📁 langchain-parsers
├── jsonParserOutput.py          → JsonOutputParser example
├── pydanticOutparser.py         → PydanticOutputParser example
├── strOutput_withoutParser.py   → StrOutputParser without chain
├── strOutput_withParser.py      → StrOutputParser with chain
├── structuredOutputParser.py    → StructuredOutputParser example
├── .gitignore                   → Files to ignore
└── README.md                    → This file
`````


---

## Author
- Name: Vanshika Jaiswal
- GitHub: https://github.com/vanshikajaizz