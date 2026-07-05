from __future__ import annotations

from math import hypot

from .run import Run


def assert_goal_reached(run: Run, tolerance: float = 0.25) -> None:
    if run.goal is None:
        raise AssertionError("Run has no goal.")

    final_pose = run.final_state.pose
    distance = hypot(final_pose.x - run.goal.x, final_pose.y - run.goal.y)
    if distance > tolerance:
        raise AssertionError(
            f"Goal not reached: final distance {distance:.3f} exceeds tolerance {tolerance:.3f}."
        )
