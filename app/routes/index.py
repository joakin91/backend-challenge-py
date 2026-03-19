
from fastapi import APIRouter
from ..controllers.health_controller import health_check

router = APIRouter(prefix="/api")

@router.get("/health")
def health():
    return health_check()
