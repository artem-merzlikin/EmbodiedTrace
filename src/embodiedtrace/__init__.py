"""EmbodiedTrace public API."""

from .assertions import (
    BehaviorAssertionError,
    Failure,
    assert_goal_reached,
    assert_stays_outside_zone,
)
from .recorder import Recorder
from .reports import export_failure_report
from .run import Pose2D, RectZone, Run, State, load_run
from .scenario import Scenario

__all__ = [
    "BehaviorAssertionError",
    "Failure",
    "Pose2D",
    "RectZone",
    "Recorder",
    "Run",
    "Scenario",
    "State",
    "assert_goal_reached",
    "assert_stays_outside_zone",
    "export_failure_report",
    "load_run",
]
