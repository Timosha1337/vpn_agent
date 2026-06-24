from fastapi import FastAPI
from api.peer import peer_router

app = FastAPI()
app.include_router(peer_router)