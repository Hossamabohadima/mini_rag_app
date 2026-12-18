import os

from fastapi import UploadFile
from .BaseController import BaseController
from .ProjectController import ProjectController
from model import ResponseStatus, ProcessingEnums
import re
from langchain_community.document_loaders import PyMuPDFLoader
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

class ProcessController(BaseController):
    def __init__(self,project_id:str):
        super().__init__()
        self.project_id = project_id
        self.project_path = ProjectController().get_project_path(project_id)

    def get_file_extension(self, file_name: str) -> str:
        """Extract the file extension from the file name."""
        return os.path.splitext(file_name)[1].lower()

    def get_file_loader(self, file_name: str):
        """Get the appropriate file loader based on the file extension."""
        extension = self.get_file_extension(file_name)
        file_path = os.path.join(self.project_path, file_name)
        if extension == ProcessingEnums.Text.value:
            return TextLoader(file_path)
        if extension == ProcessingEnums.PDF.value:
            return PyMuPDFLoader(file_path,"utf-8")
       
        else:
            return None
    def get_file_content(self, file_name: str):
        """Get the content of the file using the appropriate loader."""
        loader = self.get_file_loader(file_name)
        if loader:
            return loader.load()
        else:
            return None
    def process_file(self, file_name: str,file_content: list, chunk_size: int = 1000, chunk_overlap: int = 200):
        """Process the file and split its content into chunks."""

        text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200, length_function=len)

        file_content_text = [doc.page_content for doc in file_content]
        file_metadata = [doc.metadata for doc in file_content]

        chunks = text_splitter.create_documents(file_content_text, metadatas=file_metadata)

        return chunks
   