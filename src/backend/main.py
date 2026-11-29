from api.v1 import router
from fastapi import FastAPI
from users.router import router as user_router

app = FastAPI()

app.include_router(router=router)
app.include_router(router=user_router)
