from contextlib import asynccontextmanager
from fastapi import FastAPI
from database.connect import engine, Base
from router.link import link_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
        yield
        pass

app = FastAPI(lifespan=lifespan)

@app.get("/")
def home():
    return {
        "ok": True
    }

app.include_router(link_router)