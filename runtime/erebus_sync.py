"""Abstract interface for future Erebus synchronization services."""

from abc import ABC, abstractmethod
from typing import Any, Mapping


class ErebusSyncInterface(ABC):
    """Interface preserved for future Erebus backend integration."""

    @abstractmethod
    def sync(self, payload: Mapping[str, Any]) -> Mapping[str, Any]:
        """Synchronize a payload and return the backend result."""


class ErebusSync(ErebusSyncInterface):
    """Local placeholder implementation.

    Erebus is not required for the local application. This class preserves a
    stable integration seam while intentionally returning no remote result.
    """

    def sync(self, payload: Mapping[str, Any]) -> Mapping[str, Any]:
        return {"synced": False, "reason": "ErebusSync is not configured"}
