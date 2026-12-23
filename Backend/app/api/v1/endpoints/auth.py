
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.infrastructure.database.session import get_db
from app.schemas.auth import SignupRequest, SignupResponse
from app.services.auth_service import signup_user


router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


@router.post(
    "/signup",
    response_model=SignupResponse,
    status_code=status.HTTP_201_CREATED
)
def signup(
    signup_data: SignupRequest,
    db: Session = Depends(get_db)
):
    new_user = signup_user(db, signup_data)

    return new_user
