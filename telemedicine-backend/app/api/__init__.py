from fastapi import APIRouter

router = APIRouter()

from .users import router as users_router
from .doctors import router as doctors_router
from .patients import router as patients_router
from .appointments import router as appointments_router
from .websocket import router as websocket_router

router.include_router(users_router, prefix="/users", tags=["users"])
router.include_router(doctors_router, prefix="/doctors", tags=["doctors"])
router.include_router(patients_router, prefix="/patients", tags=["patients"])
router.include_router(appointments_router, prefix="/appointments", tags=["appointments"])
router.include_router(websocket_router, prefix="/ws", tags=["websocket"])