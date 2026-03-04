import ast
import os 
import agentops 
from fastapi import APIRouter 
from crewai import crew, Agent,Task,Crew,Process,LLM   
from pydantic import BaseModel 
from agents import parser_agent, local_expert_agent,tour_advisor_agent,budget_optimizer_agent,tour_plan_agent
from dotenv import load_dotenv 
from tasks import parser_task,local_research_task,tour_advisor_task ,budget_optimizer_task,tour_planner_task

# budget_optimization_task,logistics_planning_task,safety_risk_task

load_dotenv('.env')
# agentops_key = os.getenv("AGENT_OPS_KEY")
# agentops.init(
#     api_key =agentops_key,
#     skip_auto_end_session = True  
# )
api_router = APIRouter() 


class TripRequest(BaseModel): 
    query: str 
 

tour_crew = Crew(
    agents=[
        parser_agent,
        local_expert_agent,
        tour_advisor_agent,
        budget_optimizer_agent,
        tour_plan_agent
    ],
    tasks=[
        parser_task,
        local_research_task,
        tour_advisor_task,
        budget_optimizer_task,
        tour_planner_task
    ],
    process=Process.sequential,
    verbose=False
)



@api_router.post("/plan-trip")
async def plan_trip(request: TripRequest):
    result = tour_crew.kickoff(inputs={"user_query": request.query})
    
    if hasattr(result, 'json_dict') and result.json_dict:
        return {"result": result.json_dict}
    return {"result": result.raw}