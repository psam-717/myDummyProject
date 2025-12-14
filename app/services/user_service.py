from datetime import datetime
from typing import Optional
from bson import ObjectId
from app.database import get_database
from app.models.user import UserCreate, UserResponse
from app.utils.security import get_password_hash, verify_password


class UserService:
    """Service class for user-related operations."""

    @staticmethod
    async def get_user_by_email(email: str) -> Optional[dict]:
        """Get a user by email."""
        db = get_database()
        return await db.users.find_one({"email": email})

    @staticmethod
    async def get_user_by_username(username: str) -> Optional[dict]:
        """Get a user by username."""
        db = get_database()
        return await db.users.find_one({"username": username})

    @staticmethod
    async def get_user_by_id(user_id: str) -> Optional[dict]:
        """Get a user by ID."""
        db = get_database()
        return await db.users.find_one({"_id": ObjectId(user_id)})

    @staticmethod
    async def create_user(user_data: UserCreate) -> UserResponse:
        """Create a new user."""
        db = get_database()

        user_dict = {
            "email": user_data.email,
            "username": user_data.username,
            "hashed_password": get_password_hash(user_data.password),
            "is_active": True,
            "is_superuser": False,
            "created_at": datetime.utcnow(),
            "updated_at": datetime.utcnow()
        }

        result = await db.users.insert_one(user_dict)
        user_dict["_id"] = result.inserted_id

        return UserResponse(
            id=str(user_dict["_id"]),
            email=user_dict["email"],
            username=user_dict["username"],
            is_active=user_dict["is_active"],
            is_superuser=user_dict["is_superuser"],
            created_at=user_dict["created_at"]
        )

    @staticmethod
    async def authenticate_user(email: str, password: str) -> Optional[dict]:
        """Authenticate a user with email and password."""
        user = await UserService.get_user_by_email(email)
        if not user:
            return None
        if not verify_password(password, user["hashed_password"]):
            return None
        return user
