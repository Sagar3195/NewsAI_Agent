from crewai import Agent, LLM 
from tools import search_tool 
from dotenv import load_dotenv 
from langchain_google_genai import ChatGoogleGenerativeAI
import os 

#Load all the environment variables 
load_dotenv()

#Define the LLM model 
llm = LLM(
    model = "gemini/gemini-2.5-flash",
    api_key = os.getenv("GOOGLE_API_KEY"),
    temperature= 0.7
)

#Creating a senior researcher agent with memory 

news_researcher = Agent(
    role = "Senior Researcher",
    goal = "Uncover ground breaking techologies in {topic}",
    verbose = True,
    memory = True,
    backstory= (
        "Driven by curiosity, you're at the forefront of"
        "innovation, eager to explore and share knowledge that could change"
        "the world."

    ),
    tools = [search_tool],
    llm = llm,
    allow_delegation = True

)

#Creating the writer agent with custom tools responsible in writing news blog 
news_writer = Agent(
    role = "Writer",
    goal = "Narrate compelling tech stories about {topic}",
    verbose = True,
    memory = True,
    backstory = (
        "With a flair for simplifying complex topics, you craft"
        "engaging narratives that captivate and educate, bringing new"
        "discoveries to light in an accessible manner."
    ),
    tools = [search_tool],
    llm = llm,
    allow_delegation = False

)

