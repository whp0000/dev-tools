from app.auth.routes import router as auth_router
from app.routes.work_records import router as work_records_router
from app.routes.tools import router as tools_router
from app.routes.admin import router as admin_router

__all__ = [
    "auth_router",
    "work_records_router",
    "tools_router",
    "admin_router"
]