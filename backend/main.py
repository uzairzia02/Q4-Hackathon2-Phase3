from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from db import create_tables
from routes import chat, tasks, auth
from config import settings
import uvicorn


app = FastAPI(title="AI Chatbot with MCP Tools API", version="1.0.0")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def on_startup():
    # Create database tables
    create_tables()


# Include routers
app.include_router(chat.router, prefix="/api/{user_id}", tags=["chat"])
app.include_router(tasks.router, tags=["tasks"])  # tasks router already has its own prefix
app.include_router(auth.router, tags=["auth"])


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)