class CustomException(Exception):
    """Custom base exception for the application."""
    def __init__(self, message: str, status_code: int = 500):
        self.message = message
        self.status_code = status_code
        super().__init__(self.message)

class NotFoundException(CustomException):
    def __init__(self, message: str = "Resource not found"):
        super().__init__(message, status_code=404)

class BadRequestException(CustomException):
    def __init__(self, message: str = "Bad request"):
        super().__init__(message, status_code=400)
