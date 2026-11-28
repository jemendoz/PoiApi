import fastapi
from fastapi import FastAPI, APIRouter
from poiapi.routers import search

app = FastAPI()
main_router = APIRouter(prefix="/api/v1")

# health check
@main_router.get("/health")
async def health_check():
    return fastapi.Response({"message":"OK"})

# add segregated routers under main router
main_router.include_router(search.router)

# add main router to app
app.include_router(main_router)
