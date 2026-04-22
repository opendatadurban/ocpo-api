from fastapi import APIRouter

from app.api.routes import csd_suppliers, login, users, utils, register

api_router = APIRouter()
api_router.include_router(login.router)
api_router.include_router(register.router)
api_router.include_router(users.router)
api_router.include_router(utils.router)
api_router.include_router(csd_suppliers.router)

