from fastapi import FastAPI

from apis.chat_api import router

app = FastAPI()
app.include_router(router=router)
