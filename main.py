from fastapi import FastAPI
from fastapi.responses import HTMLResponse, JSONResponse
import uvicorn

app = FastAPI(
    title="First Jenkins API",
    description="Sample FastAPI application for Jenkins CI/CD",
    version="1.0.0",
)


@app.get("/", response_class=HTMLResponse)
async def root():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>First Jenkins API</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                background: #f4f4f4;
                display: flex;
                justify-content: center;
                align-items: center;
                height: 100vh;
                margin: 0;
            }

            .card {
                background: white;
                padding: 40px;
                border-radius: 12px;
                box-shadow: 0 4px 12px rgba(0,0,0,0.15);
                text-align: center;
            }

            h1 {
                color: #2c3e50;
            }

            p {
                color: #666;
            }

            .status {
                color: green;
                font-weight: bold;
            }
        </style>
    </head>
    <body>
        <div class="card">
            <h1>🚀 First Jenkins API</h1>
            <p>CI/CD Deployment Successful</p>
            <p>Status: <span class="status">Running</span></p>
        </div>
    </body>
    </html>
    """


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
        port=8000,
    )