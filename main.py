from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="Choose Your Own Adventure GAME API",
    description="api to generate cool stories",
    version="1.0",
    docs_url="/docs",
    redoc_url="/redoc",
)