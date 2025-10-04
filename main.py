from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.idea_endpoint import router as idea_router
from app.auth.auth_endpoints import router as auth_router

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(auth_router, prefix="/auth", tags=["Authentication"])
app.include_router(idea_router)