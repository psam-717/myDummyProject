from fastapi import APIRouter, Depends, HTTPException, status
from app.models.user import UserResponse
from app.middleware.auth import get_current_active_user, get_current_superuser
from app.services.user_service import UserService

router = APIRouter(prefix="/api/users", tags=["Users"])


@router.get("/me", response_model=UserResponse)
async def get_current_user_profile(
    current_user: UserResponse = Depends(get_current_active_user)
):
    """
    Get the current authenticated user's profile.
    Requires valid JWT token in Authorization header.
    """
    return current_user


@router.get("/{user_id}", response_model=UserResponse)
async def get_user_by_id(
    user_id: str,
    current_user: UserResponse = Depends(get_current_active_user)
):
    """
    Get a user by their ID.
    Requires authentication.
    """
    user = await UserService.get_user_by_id(user_id)

    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )

    return UserResponse(
        id=str(user["_id"]),
        email=user["email"],
        username=user["username"],
        is_active=user["is_active"],
        is_superuser=user["is_superuser"],
        created_at=user["created_at"]
    )


@router.get("/", response_model=list[UserResponse])
async def get_all_users(
    current_user: UserResponse = Depends(get_current_superuser)
):
    """
    Get all users. Admin only.
    Requires superuser privileges.
    """
    from app.database import get_database
    db = get_database()

    users = []
    async for user in db.users.find():
        users.append(UserResponse(
            id=str(user["_id"]),
            email=user["email"],
            username=user["username"],
            is_active=user["is_active"],
            is_superuser=user["is_superuser"],
            created_at=user["created_at"]
        ))

    return users
