from fastapi import FastAPI
from fastapi.responses import JSONResponse

app = FastAPI(title="Health Check API")


@app.get("/health", tags=["Health"])
async def health_check():
    return JSONResponse(
        status_code=200,
        content={
            "status": "ok",
            "service": "api",
        },
    )
