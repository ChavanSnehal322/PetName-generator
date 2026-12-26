
#  langchain llm
 
#  using Huggingface local embedding
# from langchain_huggingface import HuggingFaceEmbeddings

#  load variables from env 
from dotenv import load_dotenv

# Gemini LLM
from langchain_google_genai  import ChatGoogleGenerativeAI

#  Prompt template
from langchain_core.prompts import ChatPromptTemplate

from langchain_core.output_parsers import StrOutputParser

# loading tools for agent
from langchain.tools import tool
from langchain_community.agent_toolkits.load_tools import load_tools

#  initialize the agent and defining its type
from langchain.agents import create_agent
from langchain_classic.agents import AgentType


#  for  web page 
import streamlit


load_dotenv()

# Generate names for the user pets

def generatepetName(animal_type):

    llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")

    # response = llm.invoke("I have a pet dog and am looking for a cool name for it. " \
    # "Suggest at least five cool names for my pet.")

    prompt = ChatPromptTemplate.from_template(

        input_variable= ['animal_type'],

        template= "I have a pet {animal_type} and am looking for a cool name for it. " \
                    "Suggest at least five cool names for my pet."
    )

    parser = StrOutputParser()


    #  Chain to place LangChain component together
    name_chain = prompt | llm | parser

    response = name_chain.invoke({"animal_type": animal_type})

    return response 


def generate_pet_name(animal_type, pet_color ):
   
    llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")
    
    prompt = ChatPromptTemplate.from_template(
        # input_variables = ['animal_type','pet_color'],
        "I have a {animal_type} pet and I want a cool name for it, it is {pet_color} in color. " \
        "Suggest me five cool names for my pet."
    )

    parser = StrOutputParser()

    name_chain =  prompt | llm |  parser 

    #| output_key="pet_name" 

    response = name_chain.invoke({'animal_type': animal_type, 'pet_color': pet_color})


    return response


#  Agent
def Langchain_Agent(animal_type):

    llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite", temperature = 0.3)

    #   defining tools for agent
    tools = load_tools(["wikipedia", "llm-math"], llm=llm)

    #  initialinzing agent
    # agent = initialize_agent( llm, tools, agent= AgentType.ZERO_SHOT_REACT_DESCRIPTION, verbose = True )
    agent = create_agent(model=llm, tools=tools)

    # Invoke with a messages payload instead of .run()
    result = agent.invoke({
        "messages": [
            (
                "user",
                f"What is the average lifespan of a {animal_type}? Multiply that age by 5."
            )
        ]
    })

    # Print the final AI message text
    print(result["messages"][-1].content)

        




if __name__ == "__main__":
    # print(generatepetName("cat"))
    # print(generate_pet_name("Cat", "Calico"))
    Langchain_Agent("Cat")

