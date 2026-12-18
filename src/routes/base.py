from fastapi import FastAPI, APIRouter,Depends
import os
from helper.config import get_settings,Settings
base_router = APIRouter(
    prefix="/api/v1",
    tags=["Base"],
)

@base_router.get("/")
def welcome(    app_settings: Settings =Depends(get_settings)):
    app_name = app_settings.APP_NAME
    app_version = app_settings.APP_VERSION
    return {"message": f"Welcome {app_name}!",
            "App Name": app_name, "Version": app_version}