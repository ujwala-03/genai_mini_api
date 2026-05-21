from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import os
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

app = FastAPI(title="Mini GenAI API")

# Enable CORS for frontend communication
origins = ["*"]  # Replace "*" with your frontend URL in production
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Sample endpoint
@app.get("/greet")
def greet(name: str = "User"):
    secret_key = os.getenv("SECRET_KEY", "NotSet")
    return {"message": f"Hello, {name}!", "secret_key": secret_key}