from __future__ import annotations

from dataclasses import dataclass
from enum import Enum

class ActionType(Enum):
    PLACE = "place"
    MOVE = "move"
    CAPTURE = "capture"

@dataclass(frozen=True)
class Action:
    action_type: ActionType
    source: int | None
    destination: int
    captured_position: int | None = None