from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableSequence

load_dotenv()

model=ChatGoogleGenerativeAI(model='gemini-3.6-flash')

prompt1=PromptTemplate(
    template='Write a Joke About {topic}',
    input_varibles=['topic']
)

prompt2=PromptTemplate(
    template='Explain the following joke- {text}',
    input_varibles=['text']
)

parser=StrOutputParser()

chain=RunnableSequence(prompt1,model,parser,prompt2,model,parser)

result=chain.invoke({'topic':'AI'})

print(result)
