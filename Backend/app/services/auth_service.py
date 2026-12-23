
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from app.models.user import User
from app.models.role import Role
from app.models.user_role import UserRole
from app.schemas.auth import SignupRequest
from app.core.security import hash_password


def signup_user(db: Session, signup_data: SignupRequest) -> User:

    # Normalize email
    email = str(signup_data.email).strip().lower()

    # Check whether email already exists
    existing_user = db.scalar(
        select(User).where(User.email == email)
    )

    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email is already registered"
        )

    # Check whether phone already exists
    if signup_data.phone:
        existing_phone = db.scalar(
            select(User).where(User.phone == signup_data.phone)
        )

        if existing_phone:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Phone number is already registered"
            )

    # Find default user role
    default_role = db.scalar(
        select(Role).where(Role.name == "user")
    )

    if not default_role:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Default user role is not configured"
        )

    # Hash password using Argon2id
    hashed_password = hash_password(signup_data.password)

    # Create new user
    new_user = User(
        full_name=signup_data.full_name,
        email=email,
        phone=signup_data.phone,
        password_hash=hashed_password
    )

    try:
        db.add(new_user)
        db.flush()

        # Assign default user role
        user_role = UserRole(
            user_id=new_user.id,
            role_id=default_role.id
        )

        db.add(user_role)
        db.commit()
        db.refresh(new_user)

        return new_user

    except IntegrityError:
        db.rollback()

        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email or phone number is already registered"
        )

    except Exception:
        db.rollback()
        raise
