#imports
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate

#load dotenv
load_dotenv()

# model form
model=ChatGoogleGenerativeAI(model='gemini-3.6-flash')

# prompt form
prompt= PromptTemplate(
    template='Write a 5 line Summary with Example on {topic}',
    input_varibales=['topic']
)

# Parser for structured output
parser=StrOutputParser()


#form chain and Disply

chain=prompt | model | parser 

result=chain.invoke({'topic':'JavaScript'})
print(result)


'''
#Using Chain We Reduce the Three calls of Invoke  function 

promptResponse=prompt.invoke({'topic':'Node Js'})
# model invoke with prompt

response=model.invoke(promptResponse)


#extract result and display
result=parser.invoke(response)

print(result)

'''