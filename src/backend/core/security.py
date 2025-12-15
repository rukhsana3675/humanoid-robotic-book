from fastapi.security import OAuth2PasswordBearer
from core.errors import CustomException

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

def get_current_user(token: str = Depends(oauth2_scheme)):
    # Placeholder for actual user authentication logic
    # In a real application, this would decode and validate the token,
    # and retrieve user information from a database.
    if token == "dummy_token":
        return {"username": "test_user"}
    raise CustomException(status_code=401, message="Invalid authentication credentials")
