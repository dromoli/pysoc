from contextlib import asynccontextmanager
from fastapi import FastAPI
from routers.post import router as post_router
from database import database
from logging_conf import configure_logging

@asynccontextmanager
async def lifespan(app: FastAPI):
    configure_logging()
    await database.connect()
    yield
    await database.disconnect()

app = FastAPI(lifespan=lifespan)

app.include_router(post_router)
