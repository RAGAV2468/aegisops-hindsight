import os
from pathlib import Path
from functools import lru_cache
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field
from typing import Literal
from agent import IncidentAgent
from preflight import ReleaseAgent

load_dotenv()
app = FastAPI(title='AegisOps AI')

class Incident(BaseModel):
    incident: str = Field(min_length=10, max_length=12000)
    use_memory: bool = True

class Feedback(BaseModel):
    incident_id: str = Field(min_length=1,max_length=100)
    incident: str = Field(min_length=10,max_length=12000)
    cause: str = Field(min_length=2,max_length=3000)
    fix: str = Field(min_length=2,max_length=3000)
    outcome: Literal['resolved','failed','partially resolved']

class ReleasePlan(BaseModel):
    plan: str = Field(min_length=20, max_length=12000)

class ReleaseOutcome(BaseModel):
    release_id: str = Field(min_length=1, max_length=100)
    plan: str = Field(min_length=20, max_length=12000)
    observed: str = Field(min_length=10, max_length=3000)
    outcome: Literal['successful','rolled back','partial']

@lru_cache(maxsize=1)
def get_agent():
    from hindsight_client import Hindsight
    from groq import Groq
    if not os.getenv('HINDSIGHT_API_KEY') or not os.getenv('GROQ_API_KEY'):
        raise HTTPException(503, 'Set HINDSIGHT_API_KEY and GROQ_API_KEY in .env first.')
    memory = Hindsight(base_url=os.getenv('HINDSIGHT_API_URL','https://api.hindsight.vectorize.io'), api_key=os.environ['HINDSIGHT_API_KEY'])
    bank = os.getenv('HINDSIGHT_BANK_ID','aegisops-demo')
    return IncidentAgent(memory, Groq(api_key=os.environ['GROQ_API_KEY']), bank, os.getenv('GROQ_MODEL','openai/gpt-oss-120b'))

@app.get('/')
def home():
    return FileResponse(Path(__file__).with_name('index.html'))

@app.get('/preflight')
def preflight_home():
    return FileResponse(Path(__file__).with_name('preflight.html'))

def get_release_agent():
    agent = get_agent()
    return ReleaseAgent(agent.memory, agent.llm, os.getenv('RELEASE_BANK_ID', 'aegisops-releaseguard'), agent.model)

@app.post('/api/preflight/setup')
def preflight_setup():
    try:
        agent = get_release_agent()
        agent.memory.create_bank(bank_id=agent.bank, name='AegisOps release outcomes')
        return {'bank': agent.bank}
    except HTTPException: raise
    except Exception as e: raise HTTPException(502, f'Release bank setup failed ({type(e).__name__}). It may already exist.') from e

@app.post('/api/preflight/review')
def preflight_review(body: ReleasePlan):
    try: return get_release_agent().review(body.plan)
    except HTTPException: raise
    except Exception as e: raise HTTPException(502, f'Release review failed ({type(e).__name__}). Check keys, credits, and release bank.') from e

@app.post('/api/preflight/outcome')
def preflight_outcome(body: ReleaseOutcome):
    try: return get_release_agent().record(**body.model_dump())
    except HTTPException: raise
    except Exception as e: raise HTTPException(502, f'Release outcome failed ({type(e).__name__}). Check release bank.') from e

@app.post('/api/setup')
def setup():
    try:
        agent=get_agent()
        agent.memory.create_bank(bank_id=agent.bank,name='AegisOps incident memory')
        return {'bank':agent.bank}
    except HTTPException: raise
    except Exception as e: raise HTTPException(502, f'Bank setup failed ({type(e).__name__}). Check credentials and whether the bank already exists.') from e

@app.post('/api/analyze')
def analyze(body: Incident):
    try: return get_agent().analyze(body.incident,body.use_memory)
    except HTTPException: raise
    except Exception as e: raise HTTPException(502, f'Analysis failed ({type(e).__name__}). Check keys, credits, bank and provider status.') from e

@app.post('/api/learn')
def learn(body: Feedback):
    try: return get_agent().learn(**body.model_dump())
    except HTTPException: raise
    except Exception as e: raise HTTPException(502, f'Retain failed ({type(e).__name__}). Check keys, credits and bank.') from e

