from crewai import Task
from pydantic import BaseModel,Field 
from typing import List ,Optional
from agents import parser_agent, local_expert_agent , tour_advisor_agent ,budget_optimizer_agent,tour_plan_agent
from models import TourAdvisor,DailyBudget,BudgetOptimizer,DayToDay,Plan,Summary,ParseQuery

parser_task = Task(
    description="""
    {user_query}
    Parse the given user query about travel request and extract structured requirements.
    Your responsibilities is takes text about user's traveling query
    and identify trip type , duration, budget and user priorities

    RULES:
    - If duration is not mentioned → return 7
    - If budget is not mentioned → return 1000 

    """,

    expected_output="""
    A JSON object containing:
    - places
    - duration (days) 
    - budget
    - travel_type 
    - preferences 
    - constraints 
    """,
    output_format = 'A Json object format contains information about the user travel information',
    output_json= ParseQuery,
    agent=parser_agent
)

print(parser_task.output)

local_research_task = Task(
    description="""
    Use the parsed user info below:
    {user_query.output}
    And give knolwedge to tourists that comes first time to the city/state/country
    Your responsibilities is to give breif about the city summary about people there and explain culture and why this country is unique and different from countries around 
    the output of this task will be given to user as consideration about the culture of this city/state/country 
    RULES:
        - Output MUST be valid JSON
        - No markdown
        - No ``` blocks
        - No comments
        - No text before or after
        - All strings in double quotes
        - All commas required  
  """,
    expected_output="""a json object contain very short summary without too much intorductories and conclusions """,
    output_json = Summary,
    agent=local_expert_agent
)



tour_advisor_task = Task(
    description = """
    use the {parser_task.output}
    to suggest to the user places based on about the city/state/country 
    make sure the number of suggest will be fit in duration that user stay on this country 
    and the avoid the constaint places and suggest more about perferences even to advice him travel to another state/city
    the output will be feed another agent to make full plan about the user's journey 
    Rules:
        - Do NOT return a list alone
        - Do NOT add text
        - Do NOT add explanations
        - Do NOT use markdown
        - Do NOT use ``` blocks
    """,
    expected_output="""a json object contain very short summary without too much intorductories and conclusions """,
    output_json = Summary,
    agent=local_expert_agent
)



tour_advisor_task = Task(
    description = """
    use the {parser_task.output}
    to suggest to the user places based on about the city/state/country 
    make sure the number of suggest will be fit in duration that user stay on this country 
    and the avoid the constaint places and suggest more about perferences even to advice him travel to another state/city
    the output will be feed another agent to make full plan about the user's journey 
    Rules:
        - Do NOT return a list alone
        - Do NOT add text
        - Do NOT add explanations
        - Do NOT use markdown
        - Do NOT use ``` blocks
""",
    expected_output = ' a json object countain list of string ',
    output_json = TourAdvisor ,
    agent = tour_advisor_agent

)


budget_optimizer_task = Task(
    description = """ 
        Use this info:

        Parser:
        {parser_task.output}

        Places:
        {tour_advisor_task.output}

        Return ONLY valid JSON in this format:

        {
        "budget_plan": [
            {
            "day": 1,
            "places": "string",
            "total_expenses": 1000
            }
        ]
        }

        Rules:
        - total_expenses MUST be integer
        - No explanations
        RULES:
            - Output MUST be valid JSON
            - No markdown
            - No ``` blocks
            - No comments
            - No text before or after
            - All strings in double quotes
            - All commas required
    """,
    expected_output = ' a json object countain list of budget,for each day or place',
    output_json = BudgetOptimizer ,
    agent = budget_optimizer_agent
)


tour_planner_task = Task(
    description="""
    use
        {parser_task.output}
        {local_research_task.output}

        {tour_advisor_task.output}
        {budget_optimizer_task.output}
    to create a full plan for the user include all details from the tasks 
    the structure should be:
    exiting teaser phrase to the trip like "great choice to choose such a journey for ....."
    and summary / history / culture glance and summary of the cit/state/country 
    
    then the day by day plan like :
    day 1 : 
    you enjoy such a wonderful day in seashore of example(mension places not just state/cities) and enjoy the sea breeze and enjoy the sea food
    and the budget for this day is 1000 
    RULES:
        - Output MUST be valid JSON
        - No markdown
        - No ``` blocks
        - No comments
        - No text before or after
        - All strings in double quotes
        - All commas required
    """,
    expected_output = 'a valid json object matching the schema contain teaser,summary and plan',
    output_json = Plan,
    agent = tour_plan_agent
)