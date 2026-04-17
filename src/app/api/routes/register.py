from fastapi import APIRouter, HTTPException
from typing import Any
from app.api.deps import SessionDep
from app.crud import CRUDUsers
from app.models.api.users import (
    UserCreateRequest,
    UserCreateResponse,
)

router = APIRouter(tags=["register"])

@router.post("/signup", response_model=UserCreateResponse, status_code=201)
async def register_user(
    session: SessionDep,
    user_in: UserCreateRequest,
) -> Any:
    """## Create a new user account.

    **Request Body**:
    - email (str): User email address
    - password (str): User password
    - re_password (str): User password confirmation
    - full_name (str): User's full name
    - is_active (bool, optional): User active status
    - is_superuser (bool, optional): User superuser status

    **Returns**:
    - id (UUID): User unique identifier
    - email (str): User email address
    - is_active (bool): User active status
    - is_superuser (bool): User superuser status
    - full_name (str): User's full name

    **Raises**:
    - HTTPException: 400 if email already exists

    **Permissions**:
    - No authentication required
    """
    user = await CRUDUsers.get_user_by_email(
        session=session, email=user_in.email
    )
    if user:
        raise HTTPException(
            status_code=400,
            detail="The user with this email already exists in the system",
        )
    
    if user_in.password != user_in.re_password:
        raise HTTPException(
            status_code=400,
            detail="Password mismatch, please check your password and try again",
        )

    created_user = await CRUDUsers.create_user_with_hashed_password(
        session=session, user_in=user_in, password=user_in.password
    )
    response = UserCreateResponse(
        id=created_user.id,
        email=created_user.email,
        is_active=created_user.is_active,
        is_superuser=created_user.is_superuser,
        full_name=created_user.full_name,
    )
    return response
