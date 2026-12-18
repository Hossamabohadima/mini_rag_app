import os

from fastapi import UploadFile
from .BaseController import BaseController
from .ProjectController import ProjectController
from model import ResponseStatus
import re

class DataController(BaseController):
    def __init__(self):
        super().__init__()
        self.size_scale=1024*1024  # 1 MB in bytes
    def validate_uploaded_file(self, file:UploadFile):
        # Validate file type
        if file.content_type not in self.app_settings.FILE_ALLOWED_TYPES:
            return False , ResponseStatus.FILE_TYPE_NOT_SUPPORTED.value
        # Validate file size
        if file.size > self.app_settings.FILE_MAX_SIZE * self.size_scale:
            return False, ResponseStatus.FILE_SIZE_EXCEEDED.value

        return True, ResponseStatus.FILE_VALIDATION_SUCCESS.value
    def generate_unique_filepath(self, original_file_name: str, project_id: str) -> str:
        random_string = self.generate_random_string()
        project_path = ProjectController().get_project_path(project_id)
        cleaned_file_name = self.get_unique_filename(original_file_name, project_id)
        new_file_path = os.path.join(project_path, f"{random_string}_{cleaned_file_name}")
        while os.path.exists(new_file_path):
            random_string = self.generate_random_string()
            new_file_path = os.path.join(project_path, f"{random_string}_{cleaned_file_name}")
        return new_file_path,f"{random_string}_{cleaned_file_name}"
    
    def get_unique_filename(self, original_file_name: str, project_id: str) -> str:
        cleaned_file_name = re.sub(r'[^\w.]', '', original_file_name)
        cleaned_file_name = cleaned_file_name.replace(" ", "_")
        return cleaned_file_name