from fastapi import FastAPI
from dotenv import load_dotenv

from .database import Base, engine
from .routes import auth_routes, task_routes

load_dotenv()

app = FastAPI(
    title="Task Manager API",
    description="A secure task manager API with user authentication and JWT protection.",
    version="1.0.0",
)

Base.metadata.create_all(bind=engine)

app.include_router(auth_routes.router, prefix="/auth", tags=["Auth"])
app.include_router(task_routes.router, prefix="/api", tags=["Tasks"])


@app.get("/")
def home():
    return {
        "message": "Task Manager API running",
        "docs": "/docs",
    }