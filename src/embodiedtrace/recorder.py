from __future__ import annotations

import json
from pathlib import Path

from .run import Pose2D, RectZone, Run, State
from .scenario import Scenario


class Recorder:
    def __init__(
        self,
        output_dir: str | Path,
        run_id: str = "run",
        goal: Pose2D | None = None,
        forbidden_zones: list[RectZone] | None = None,
        scenario: Scenario | None = None,
    ):
        self.output_dir = Path(output_dir)
        if scenario is not None:
            if run_id == "run":
                run_id = scenario.name
            if goal is None:
                goal = scenario.goal
            if forbidden_zones is None:
                forbidden_zones = scenario.forbidden_zones

        self.run_id = run_id
        self.goal = goal
        self.forbidden_zones = list(forbidden_zones or [])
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
        run = Run(
            run_id=self.run_id,
            goal=self.goal,
            forbidden_zones=self.forbidden_zones,
            states=list(self._states),
        )
        with trace_path.open("w", encoding="utf-8") as file:
            json.dump(run.to_dict(), file, indent=2)
            file.write("\n")
        return trace_path
