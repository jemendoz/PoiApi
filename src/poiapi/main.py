from fastapi import FastAPI, APIRouter
from poiapi.routers import search
from poiapi.persist import handler
from poiapi.ln import ln

app = FastAPI()
main_router = APIRouter(prefix="/api/v1")

@main_router.get("/")
async def root():
    return {"message": "Hello World"}

# add segregated routers under main router
main_router.include_router(search.router)

# add main router to app
app.include_router(main_router)
