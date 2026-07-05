from __future__ import annotations

import json
from dataclasses import dataclass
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
class Run:
    run_id: str
    states: list[State]
    goal: Pose2D | None = None

    @property
    def final_state(self) -> State:
        if not self.states:
            raise ValueError("Run has no states.")
        return self.states[-1]

    def to_dict(self) -> dict[str, Any]:
        return {
            "run_id": self.run_id,
            "goal": self.goal.to_dict() if self.goal else None,
            "states": [state.to_dict() for state in self.states],
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "Run":
        goal_data = data.get("goal")
        return cls(
            run_id=str(data["run_id"]),
            goal=Pose2D.from_dict(goal_data) if goal_data else None,
            states=[State.from_dict(state) for state in data.get("states", [])],
        )


def load_run(path: str | Path) -> Run:
    run_path = Path(path)
    trace_path = run_path / "trace.json" if run_path.is_dir() else run_path
    with trace_path.open("r", encoding="utf-8") as file:
        return Run.from_dict(json.load(file))
