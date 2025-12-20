from fastapi import APIRouter, FastAPI

from app.modules.user.router import router as user_router

router = APIRouter()

app = FastAPI(title="Flight System Test")

app.include_router(user_router, tags=["Users"])


@app.get("/")
def read_root():
    return {"status": "ok", "message": "Docker is working with uv!"}
