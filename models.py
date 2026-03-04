from pydantic import BaseModel,Field 
from typing import Optional , List 

class ParseQuery(BaseModel):
    places:str = Field(title='user places city/state/country') 
    duration: Optional[int] = None
    budget: Optional[int] = None
    travel_type: Optional[str] = None
    preferences: List[str] = []
    constraints: Optional[str] = None
class Summary(BaseModel):
    summary:str = Field(title='short summary about the city/state/country')


class TourAdvisor(BaseModel):
    places : List[str]

class DailyBudget(BaseModel):
    day:int 
    places:str
    total_expenses:int 

class BudgetOptimizer(BaseModel):
    budget_plan: List[DailyBudget]

class DayToDay(BaseModel):
    day: int
    description: str
    places: List[str]
    budget: int

class Plan(BaseModel):
    summary: str
    teaser:str
    plan : List[DayToDay]