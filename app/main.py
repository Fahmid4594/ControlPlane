from fastapi import FastAPI
from app.core.config import settings
from app.api.routes import router



app = FastAPI(title="ControlPlane GRC API")

app.include_router(router,prefix="/api")


@app.get("/")
async def health_check():
    return {"status":"ControlPlane is active"}
