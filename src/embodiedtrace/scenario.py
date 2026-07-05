from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from .run import Pose2D, RectZone


@dataclass(frozen=True)
class Scenario:
    name: str
    start: Pose2D
    goal: Pose2D
    forbidden_zones: list[RectZone] = field(default_factory=list)
    description: str = ""
    expected_behavior: str = ""

    def to_dict(self) -> dict[str, Any]:
        return {
            "name": self.name,
            "description": self.description,
            "expected_behavior": self.expected_behavior,
            "start": self.start.to_dict(),
            "goal": self.goal.to_dict(),
            "forbidden_zones": [zone.to_dict() for zone in self.forbidden_zones],
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "Scenario":
        return cls(
            name=str(data["name"]),
            description=str(data.get("description", "")),
            expected_behavior=str(data.get("expected_behavior", "")),
            start=Pose2D.from_dict(data["start"]),
            goal=Pose2D.from_dict(data["goal"]),
            forbidden_zones=[
                RectZone.from_dict(zone) for zone in data.get("forbidden_zones", [])
            ],
        )

    @classmethod
    def load(cls, path: str | Path) -> "Scenario":
        with Path(path).open("r", encoding="utf-8") as file:
            return cls.from_dict(json.load(file))
