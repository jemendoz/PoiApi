import fastapi
from fastapi import FastAPI, APIRouter
from poiapi.routers import search, create

app = FastAPI()
main_router = APIRouter(prefix="/api/v1")

# health check
@main_router.get("/health")
async def health_check():
    return fastapi.Response("Health OK")

# add segregated routers under main router
main_router.include_router(search.router)
main_router.include_router(create.router)

# add main router to app
app.include_router(main_router)
