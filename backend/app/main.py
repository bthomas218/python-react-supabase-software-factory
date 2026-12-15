from fastapi import FastAPI

from app.api.status import router

app = FastAPI(title="Software Factory")
app.include_router(router)
