"""Approval controlled actions."""

from dataclasses import dataclass, asdict
from datetime import datetime, timezone
from typing import Any
import json


WRITE_ACTIONS = {
    "publish_post",
    "schedule_post",
    "send_message",
    "send_connection_request",
    "submit_application",
    "edit_profile",
}


@dataclass
class ActionRequest:
    action: str
    target: dict[str, Any]
    payload: dict[str, Any]
    status: str = "needs_approval"
    approved_at: str | None = None

    def approve(self) -> None:
        if self.action in WRITE_ACTIONS:
            self.status = "approved"
            self.approved_at = datetime.now(timezone.utc).isoformat()

    def to_json(self) -> str:
        return json.dumps(asdict(self), indent=2)


def create_request(action: str, target: dict[str, Any], payload: dict[str, Any]) -> ActionRequest:
    """Create a request that stays blocked until explicitly approved."""
    return ActionRequest(action=action, target=target, payload=payload)
