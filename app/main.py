from fastapi import FastAPI
from app.config.db import Base, engine
from app.routers import item_router

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Sales API")

# Register routers
app.include_router(item_router.router)
