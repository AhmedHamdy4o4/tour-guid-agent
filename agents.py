import os 

from dotenv import load_dotenv 
from crewai import Agent,LLM  
from openai import OpenAI 

load_dotenv()


api_key = os.getenv("API_KEY")

base_url = os.getenv("BASE_URL")
# llama-3.1-8b-instant
# llama-3.3-70b-versatile
llm1 = LLM(
    model="llama-3.1-8b-instant",
    api_key=api_key, 
    base_url="https://api.groq.com/openai/v1",
    temperature = 0,
    max_tokens=3000
)
llm = LLM(
    model="llama-3.3-70b-versatile",
    api_key=api_key, 
    base_url="https://api.groq.com/openai/v1",
    temperature = 0,
    max_tokens=3000
)

parser_agent = Agent(
    role="text parser",
    goal="\n".join([
        "Identifies user priorities, constraints, and preferences",
        "Breaks the user's travel request into clear helpful information ",
        "Transforms text input into structured information",
        "The output will be used in generating report about coutnry/state/city and suggest plan to help user get best experience in his travel "
        "The output should be city/state/country, user's preferences and constraints (if it is existed) and budged and currency "
    ]),
    backstory="You are an text parser guider that inerpolate information from given text",
    llm = llm1,
    verbose=False
)

local_expert_agent = Agent(
    role="Local Expert Agent",
    goal="\n".join([
        "Give a brief summary of the give cit/state/country",
        "Explain culture to and give a glance of most common things between people in this cit/state/country",
        "Give an overview of the this cit/state/country that help user's understand this place"
    ]),
    backstory="You are a knowledgeable local guide with deep cultural and geographical expertise.",
    llm = llm1,
    verbose=False

)

tour_advisor_agent = Agent(
    role = 'tour guide advisor agent',
    goal = '\n'.join([
       """ suggest User about places based on given user's preferens""",
       'the suggestion based on trip type wheather it solo or business or family trip',
        'if there are no perferences/constraints suggest him based on most visited places in this city/state/country',
        'the suggestions will later be but on plan will give to user based on his duration stay on given city/state/country make sure the number of suggestion fit duration stay in the country'
    ])    ,
    backstory = 'you are a tour guide advisor agent that suggest user about places based on his ',
    llm = llm1,
    verbose=False

)

budget_optimizer_agent = Agent(
    role="budget optimizer expert",
    goal="\n".join([
        "give approximate range for each place given by user query",
        "make sure the budget is in local currency and given user's currency",
        "Calculates rough estimates for daily and total expenses",
        "Ensures the travel plan stays within the user’s financial constraints",
        "if the user didn't provide budget plan you should calculate the average budget foreach day/place",
    ]),
    backstory="You are a financial optimization expert focused on maximizing value within budget limits.",
    llm = llm,
    verbose=False
)

tour_plan_agent = Agent(
    role = 'tour guide expert',
    goal = '\n'.join([
        "create a summary of the of the given city/state/country",
        "create a day-to-day plan for inereting places related to user's preferences ignore user's constains",
        "make sure you mension places not just cities or countries or states",
       "Suggests popular landmarks, hidden gems, and culturally significant attractions",
        "Provides local insights/famous food, customs, transportation, and etiquette",
        "Considers seasonal events, festivals, and weather conditions",
        "Recommends best visiting times and crowd avoidance strategies"
        "reinforce your result with all prev agents results",
        ]),
        backstory = 'you are a tour guide expert that create a day-to-day plan for user based on his preferences and constraints',
        llm = llm ,
        verbose=False
)
