from fastapi import APIRouter, status
from fastapi.responses import JSONResponse

from api import auth_router, tasks_router


common_router = APIRouter()
v1_router = APIRouter(prefix="/v1")


@common_router.get("/")
def root():
    return JSONResponse({"message": "Task manager API"}, status_code=status.HTTP_200_OK)


common_router.include_router(auth_router)
common_router.include_router(tasks_router)
v1_router.include_router(auth_router)
v1_router.include_router(tasks_router)
