from fastapi import FastAPI
from database.base import Base
from database.session import engine
import database.models  
from routes import events
app = FastAPI(title="Event Management API", version="1.0.0")
from fastapi.middleware.cors import CORSMiddleware
@app.on_event("startup")
async def startup_event():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


origins = [
    "http://localhost:5173",  
    "http://127.0.0.1:5173"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,      
    allow_credentials=True,
    allow_methods=["*"],        
    allow_headers=["*"],        
)

@app.get("/")
async def read_root():
    return {"message": "Welcome to the Event Management API"}
app.include_router(events.router)
