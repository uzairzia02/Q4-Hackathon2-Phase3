from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.routes import tasks
from backend.routes import auth
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Create the FastAPI app
app = FastAPI(
    title="hackathon-todo API",
    description="REST API for the hackathon-todo full-stack web application",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],  # Allow requests from frontend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
    # Expose the authorization header to client-side applications
    expose_headers=["Access-Control-Allow-Origin", "Authorization"]
)

# Include the task routes
app.include_router(tasks.router)

# Include the auth routes
app.include_router(auth.router)

@app.get("/")
def read_root():
    return {"message": "Welcome to the hackathon-todo API"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}