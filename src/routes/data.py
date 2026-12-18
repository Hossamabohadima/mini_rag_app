from fastapi import FastAPI, APIRouter,Depends, UploadFile,status
from fastapi.responses import JSONResponse
from model import ResponseStatus
import os
from helper.config import get_settings,Settings
from controller import DataController, ProjectController, ProcessController
import aiofiles
import logging
from .schemes.data import ProcessRequest
logger = logging.getLogger("uvicorn.error")
data_router = APIRouter(
    prefix="/api/v1/data",
    tags=["api_v1","Data"],
)

@data_router.post("/upload/{project_id}")
async def upload_data(project_id: str,file : UploadFile,
                 app_settings: Settings = Depends(get_settings)):
    data_controller = DataController()
    is_valid , message = data_controller.validate_uploaded_file(file)

    if not is_valid:
        return JSONResponse(status_code=status.HTTP_400_BAD_REQUEST, content={"is_valid": is_valid, "message": message, "project_id": project_id, "file_name": file.filename})
    project_path = ProjectController().get_project_path(project_id)
    file_path,file_id = data_controller.generate_unique_filepath(file.filename, project_id)
    try:
        async with aiofiles.open(file_path, 'wb') as out_file:
                while chunck := await file.read(app_settings.FILE_DEFAULT_CHUNK_SIZE):
                    await out_file.write(chunck)

    except Exception as e:
        logger.error(f"Error occurred while saving the file: {e}")
        return JSONResponse(status_code=status.HTTP_400_BAD_REQUEST, content={"is_valid": False, "message": ResponseStatus.FILE_UPLOAD_FAILED.value, "project_id" : project_id, "file_name": file.filename})
    return JSONResponse( content={"is_valid": is_valid, "message": ResponseStatus.FILE_UPLOAD_SUCCESS.value, "project_id": project_id, "file_id": file_id})

@data_router.post("/process/{project_id}")
async def process_data(project_id: str, request: ProcessRequest):
    file_id = request.file_id
    chunk_size = request.chunk_size
    overlap_size = request.overlap_size
    do_reset = request.do_reset
    process_controller = ProcessController(project_id)

    filecontent = process_controller.get_file_content(file_id)
    
    file_chunks = process_controller.process_file(file_id, filecontent, chunk_size, overlap_size)

    if file_chunks is None or len(file_chunks) == 0:
        return JSONResponse(status_code=status.HTTP_400_BAD_REQUEST, content={ "message": ResponseStatus.PROCESSING_FAILED.value, "project_id" : project_id, "file_id": file_id})
    else:
        return file_chunks