from fastapi import FastAPI
from fastapi.responses import JSONResponse
import uvicorn

app = FastAPI(
    title="First Jenkins API",
    description="Sample FastAPI application for Jenkins CI/CD",
    version="1.0.0",
)


@app.get("/")
async def root():
    return {
        "message": "Hello from First Jenkins!",
        "status": "running",
    }


@app.get("/health")
async def health():
    return JSONResponse(
        status_code=200,
        content={
            "status": "healthy",
        },
    )


@app.get("/hello/{name}")
async def hello(name: str):
    return {
        "message": f"Hello, {name}!",
    }


if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000
    )
