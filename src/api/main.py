from fastapi import FastAPI

from src.api.webhooks import router as webhooks_router

app = FastAPI(title="aiMessage")
app.include_router(webhooks_router)


@app.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok"}
