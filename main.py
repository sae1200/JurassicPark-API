""" API Project, using SwaggerUI for API endpoints, and a local SQLite DB for persistent storage.
    To activate virtual environment:        dino_app/venv/Scripts/activate 
    To initialize and seed database:        python ./dino_app/dino_database.py
    To start the app (cd to parent folder): uvicorn dino_app.main:app --reload --port 8001
    Author: Sam Ellis | sae1200@rit.edu """
from fastapi import FastAPI

from routers import dino_router
from routers import user_router

app = FastAPI(title="JurassicPark API")
app.include_router(dino_router.router)
app.include_router(user_router.router)