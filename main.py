from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI 
import base 
app = FastAPI()

app.include_router(base.api_router)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  
    allow_methods=["*"],
    allow_headers=["*"],
)