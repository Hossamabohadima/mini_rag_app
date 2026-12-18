from enum import Enum

class ResponseStatus(Enum):
    FILE_UPLOAD_SUCCESS = "file_upload_success"
    FILE_TYPE_NOT_SUPPORTED = "file_type_not_allowed"
    FILE_SIZE_EXCEEDED = "file_size_exceeded"
    FILE_UPLOAD_FAILED = "file_upload_failed"
    FILE_VALIDATION_SUCCESS = "file_validation_success"
    PROCESSING_SUCCESS = "file_processing_success"
    PROCESSING_FAILED = "file_processing_failed"