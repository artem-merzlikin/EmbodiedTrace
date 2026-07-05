from __future__ import annotations

from dataclasses import dataclass, field
from math import hypot
from typing import Any

from .run import Run


@dataclass(frozen=True)
class Failure:
    check: str
    message: str
    evidence: dict[str, Any] = field(default_factory=dict)


class BehaviorAssertionError(AssertionError):
    def __init__(self, failure: Failure):
        self.failure = failure
        super().__init__(failure.message)


def assert_goal_reached(run: Run, tolerance: float = 0.25) -> None:
    if run.goal is None:
        raise BehaviorAssertionError(
            Failure(check="goal_reached", message="Run has no goal.")
        )

    final_pose = run.final_state.pose
    distance = hypot(final_pose.x - run.goal.x, final_pose.y - run.goal.y)
    if distance > tolerance:
        raise BehaviorAssertionError(
            Failure(
                check="goal_reached",
                message=(
                    f"Goal not reached: final distance {distance:.3f} "
                    f"exceeds tolerance {tolerance:.3f}."
                ),
                evidence={
                    "goal_x": run.goal.x,
                    "goal_y": run.goal.y,
                    "final_x": final_pose.x,
                    "final_y": final_pose.y,
                    "distance": round(distance, 3),
                    "tolerance": tolerance,
                },
            )
        )


def assert_stays_outside_zone(run: Run, zone_name: str) -> None:
    zone = next((zone for zone in run.forbidden_zones if zone.name == zone_name), None)
    if zone is None:
        raise BehaviorAssertionError(
            Failure(
                check="stays_outside_zone",
                message=f"Forbidden zone '{zone_name}' was not found in run.",
            )
        )

    violating_states = [state for state in run.states if zone.contains(state.pose)]
    if violating_states:
        first = violating_states[0]
        raise BehaviorAssertionError(
            Failure(
                check="stays_outside_zone",
                message=(
                    f"Robot entered forbidden zone '{zone.name}' at t={first.t:.2f}s."
                ),
                evidence={
                    "zone": zone.name,
                    "zone_x_min": zone.x_min,
                    "zone_x_max": zone.x_max,
                    "zone_y_min": zone.y_min,
                    "zone_y_max": zone.y_max,
                    "first_violation_t": first.t,
                    "first_violation_x": first.pose.x,
                    "first_violation_y": first.pose.y,
                    "samples_inside": len(violating_states),
                },
            )
        )
