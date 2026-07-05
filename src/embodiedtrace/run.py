from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any


@dataclass(frozen=True)
class Pose2D:
    x: float
    y: float
    theta: float = 0.0

    def to_dict(self) -> dict[str, float]:
        return {"x": self.x, "y": self.y, "theta": self.theta}

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "Pose2D":
        return cls(
            x=float(data["x"]),
            y=float(data["y"]),
            theta=float(data.get("theta", 0.0)),
        )


@dataclass(frozen=True)
class State:
    t: float
    pose: Pose2D

    def to_dict(self) -> dict[str, Any]:
        return {"t": self.t, "pose": self.pose.to_dict()}

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "State":
        return cls(t=float(data["t"]), pose=Pose2D.from_dict(data["pose"]))


@dataclass(frozen=True)
class RectZone:
    name: str
    x_min: float
    x_max: float
    y_min: float
    y_max: float

    def contains(self, pose: Pose2D) -> bool:
        return self.x_min <= pose.x <= self.x_max and self.y_min <= pose.y <= self.y_max

    def to_dict(self) -> dict[str, Any]:
        return {
            "name": self.name,
            "x_min": self.x_min,
            "x_max": self.x_max,
            "y_min": self.y_min,
            "y_max": self.y_max,
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "RectZone":
        return cls(
            name=str(data["name"]),
            x_min=float(data["x_min"]),
            x_max=float(data["x_max"]),
            y_min=float(data["y_min"]),
            y_max=float(data["y_max"]),
        )


@dataclass(frozen=True)
class Run:
    run_id: str
    states: list[State]
    goal: Pose2D | None = None
    forbidden_zones: list[RectZone] = field(default_factory=list)

    @property
    def final_state(self) -> State:
        if not self.states:
            raise ValueError("Run has no states.")
        return self.states[-1]

    def to_dict(self) -> dict[str, Any]:
        return {
            "run_id": self.run_id,
            "goal": self.goal.to_dict() if self.goal else None,
            "forbidden_zones": [zone.to_dict() for zone in self.forbidden_zones],
            "states": [state.to_dict() for state in self.states],
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "Run":
        goal_data = data.get("goal")
        return cls(
            run_id=str(data["run_id"]),
            goal=Pose2D.from_dict(goal_data) if goal_data else None,
            forbidden_zones=[
                RectZone.from_dict(zone) for zone in data.get("forbidden_zones", [])
            ],
            states=[State.from_dict(state) for state in data.get("states", [])],
        )


def load_run(path: str | Path) -> Run:
    run_path = Path(path)
    trace_path = run_path / "trace.json" if run_path.is_dir() else run_path
    with trace_path.open("r", encoding="utf-8") as file:
        return Run.from_dict(json.load(file))
