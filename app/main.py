from fastapi import FastAPI
from . import models, database
from .routes import router


models.Base.metadata.create_all(bind=database.engine)

app=FastAPI(title="Blogging API", description="A simple blogging API with CRUD operations", version="1.0.0")
app.include_router(router)