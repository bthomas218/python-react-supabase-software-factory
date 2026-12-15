from fastapi import APIRouter, Response, status

from app.schemas.status import ConnectionStatus
from app.services.database import check_database

router = APIRouter(prefix="/api")


@router.get(
    "/status",
    responses={503: {"model": ConnectionStatus, "description": "Database unavailable"}},
)
def connection_status(response: Response) -> ConnectionStatus:
    database = check_database()
    response.headers["Cache-Control"] = "no-store"
    if database != "reachable":
        response.status_code = status.HTTP_503_SERVICE_UNAVAILABLE
    return ConnectionStatus(database=database)
