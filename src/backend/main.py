from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse
from core.config import settings
from core.errors import CustomException, NotFoundException, BadRequestException
from core.logging import configure_logging
from api import chapter_endpoints # Import the new router

configure_logging()

app = FastAPI(title="Textbook Generation API")

app.include_router(chapter_endpoints.router, prefix="/api/v1", tags=["Chapter Generation"])

@app.exception_handler(CustomException)
async def custom_exception_handler(request: Request, exc: CustomException):
    return JSONResponse(
        status_code=exc.status_code,
        content={"message": exc.message},
    )


@app.exception_handler(NotFoundException)
async def not_found_exception_handler(request: Request, exc: NotFoundException):
    return JSONResponse(
        status_code=status.HTTP_404_NOT_FOUND,
        content={"message": exc.message},
    )

@app.exception_handler(BadRequestException)
async def bad_request_exception_handler(request: Request, exc: BadRequestException):
    return JSONResponse(
        status_code=status.HTTP_400_BAD_REQUEST,
        content={"message": exc.message},
    )

@app.get("/")
async def root():
    return {"message": "Welcome to the Textbook Generation API"}

# Example of how to use settings
# @app.get("/settings")
# async def get_settings():
#     return {"database_url": settings.DATABASE_URL, "openai_api_key": settings.OPENAI_API_KEY}