from typing import Literal

from pydantic import BaseModel

DatabaseStatus = Literal["reachable", "unreachable", "unconfigured"]


class ConnectionStatus(BaseModel):
    api: Literal["reachable"] = "reachable"
    database: DatabaseStatus
