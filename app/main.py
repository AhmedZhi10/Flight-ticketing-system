from fastapi import FastAPI

app = FastAPI(title="Flight System Test")


@app.get("/")
def read_root():
    return {"status": "ok", "message": "Docker is working with uv!"}
