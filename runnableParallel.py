
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel,RunnableSequence
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

model=ChatGoogleGenerativeAI(model='gemini-3.6-flash')

prompt1=PromptTemplate(
    template='Generate Tweet About - {topic}',
    input_varibles=['topic']
)

prompt2=PromptTemplate(
    template='Generate LinkedIn Post about -{topic}',
    input_varibles=['topic']
)

parser=StrOutputParser()

parallelChain=RunnableParallel({
    'tweet':RunnableSequence(prompt1,model,parser),
    'linkedIn':RunnableSequence(prompt2,model,parser)
})

result=parallelChain.invoke({'topic':"Ai"})

print(result['tweet'])
print("/n/n/n/n/n/n/n")
print(result['linkedIn'])


