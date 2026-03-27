from fastapi import FastAPI

from api.router import common_router, v1_router
from core.database import Base, engine
from core.exceptions import AppException, app_exception_handler


app = FastAPI()
app.add_exception_handler(AppException, app_exception_handler)
app.include_router(common_router)
app.include_router(v1_router)

Base.metadata.create_all(bind=engine)
