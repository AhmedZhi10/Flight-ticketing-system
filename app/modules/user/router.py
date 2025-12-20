from fastapi import APIRouter

from .schema import UserCreate, UserRead, UserUpdate
from .service import auth_backend, fastapi_users

router = APIRouter()

# Register (Signup)
router.include_router(
    fastapi_users.get_register_router(UserRead, UserCreate),
    prefix="/auth",
    tags=["auth"],
)

# Login (JWT)
router.include_router(
    fastapi_users.get_auth_router(auth_backend),
    prefix="/auth/jwt",
    tags=["auth"],
)

# User Management (Profile)
router.include_router(
    fastapi_users.get_users_router(UserRead, UserUpdate),
    prefix="/users",
    tags=["users"],
)
