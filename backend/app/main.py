from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from websocket_router import router as ws_router
from rest_router import router as api_router

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(ws_router)
app.include_router(api_router)
