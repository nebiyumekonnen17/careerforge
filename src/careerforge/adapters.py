"""Common adapter contracts for CareerForge."""

from dataclasses import dataclass
from typing import Any, Protocol

from .actions import ActionRequest, create_request


class Adapter(Protocol):
    """A service adapter that can prepare an action."""

    service: str

    def prepare(self, action: str, target: dict[str, Any], payload: dict[str, Any]) -> ActionRequest:
        ...


@dataclass
class DraftAdapter:
    """Safe adapter used until a real service connection is configured."""

    service: str = "draft only"

    def prepare(self, action: str, target: dict[str, Any], payload: dict[str, Any]) -> ActionRequest:
        safe_target = dict(target)
        safe_target["service"] = self.service
        return create_request(action, safe_target, payload)


def prepare_action(adapter: Adapter, action: str, target: dict[str, Any], payload: dict[str, Any]) -> ActionRequest:
    """Create a blocked request through the selected adapter."""
    return adapter.prepare(action, target, payload)
