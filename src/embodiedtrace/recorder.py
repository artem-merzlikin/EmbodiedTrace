from __future__ import annotations

import json
from pathlib import Path

from .run import Pose2D, Run, State


class Recorder:
    def __init__(self, output_dir: str | Path, run_id: str = "run", goal: Pose2D | None = None):
        self.output_dir = Path(output_dir)
        self.run_id = run_id
        self.goal = goal
        self._states: list[State] = []

    def __enter__(self) -> "Recorder":
        self.output_dir.mkdir(parents=True, exist_ok=True)
        return self

    def __exit__(self, exc_type: object, exc: object, traceback: object) -> None:
        if exc_type is None:
            self.save()

    def log_state(self, state: State) -> None:
        self._states.append(state)

    def save(self) -> Path:
        trace_path = self.output_dir / "trace.json"
        run = Run(run_id=self.run_id, goal=self.goal, states=list(self._states))
        with trace_path.open("w", encoding="utf-8") as file:
            json.dump(run.to_dict(), file, indent=2)
            file.write("\n")
        return trace_path
