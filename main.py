""" API Project, using SwaggerUI for API endpoints, and a local SQLite DB for persistent storage.
    To activate virtual environment:        dino_app/venv/Scripts/activate 
    To initialize and seed database:        python ./dino_app/dino_database.py
    To start the app (cd to parent folder): uvicorn dino_app.main:app --reload --port 8001
    Author: Sam Ellis | sae1200@rit.edu """
from fastapi import FastAPI

from dino_app.routers import dino_router

app = FastAPI(title="JurassicPark API")
app.include_router(dino_router.router)