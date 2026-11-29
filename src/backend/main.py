from api.v1 import router
from core.lifespan import lifespan
from fastapi import FastAPI
from users.router import router as user_router

app = FastAPI(lifespan=lifespan)

app.include_router(router=router)
app.include_router(router=user_router)
