from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.database import engine, Base
from app.api import routes


@asynccontextmanager
async def lifespan(_app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    print("Database initialized")
    yield

app = FastAPI(title="CRM AI Service", lifespan=lifespan)
app.include_router(routes.router)
