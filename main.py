from fastapi import FastAPI
from util.database import init_db
from controller.person import router as person_router
from controller.address import router as address_router

app = FastAPI(title="FastAPI + SQLModel - MVC + Repository")

init_db()

app.include_router(person_router)
app.include_router(address_router)

@app.get("/")
def health():
    return {"status": "ok"}