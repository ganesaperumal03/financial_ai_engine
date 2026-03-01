from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.api.routes import router
from app.database.db_session import engine, Base


# ==============================
# Lifespan Event (DB Init)
# ==============================

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Create DB tables
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    yield

    # Shutdown logic (optional)
    # You can close connections here if needed


# ==============================
# Create FastAPI App
# ==============================

app = FastAPI(
    title="AI Financial Statement Intelligence Engine",
    description="RAG-based Financial Analysis System",
    version="1.0.0",
    lifespan=lifespan
)

# ==============================
# Include Routes
# ==============================

app.include_router(router)