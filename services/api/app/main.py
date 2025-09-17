from fastapi import FastAPI
from .api import router

app = FastAPI(title="Developer Intelligence API")
app.include_router(router)
