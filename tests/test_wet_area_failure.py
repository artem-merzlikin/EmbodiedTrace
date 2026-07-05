import tempfile
import unittest
from pathlib import Path

from embodiedtrace import (
    BehaviorAssertionError,
    Pose2D,
    Recorder,
    RectZone,
    Scenario,
    State,
    assert_stays_outside_zone,
    export_failure_report,
    load_run,
)


class WetAreaFailureTest(unittest.TestCase):
    def test_forbidden_zone_failure_includes_grounded_evidence(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            output_dir = Path(temp_dir) / "run"
            wet_area = RectZone(
                name="wet_area",
                x_min=1.0,
                x_max=2.0,
                y_min=-0.5,
                y_max=0.5,
            )

            with Recorder(output_dir, forbidden_zones=[wet_area]) as rec:
                rec.log_state(State(t=0.0, pose=Pose2D(x=0.0, y=0.0)))
                rec.log_state(State(t=1.0, pose=Pose2D(x=1.5, y=0.0)))

            run = load_run(output_dir)

            with self.assertRaisesRegex(BehaviorAssertionError, "wet_area") as ctx:
                assert_stays_outside_zone(run, "wet_area")

            failure = ctx.exception.failure
            self.assertEqual(failure.check, "stays_outside_zone")
            self.assertEqual(failure.evidence["first_violation_t"], 1.0)
            self.assertEqual(failure.evidence["first_violation_x"], 1.5)

    def test_report_writes_failure_message_and_evidence(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            output_dir = Path(temp_dir) / "run"
            report_path = output_dir / "report.md"
            wet_area = RectZone(
                name="wet_area",
                x_min=1.0,
                x_max=2.0,
                y_min=-0.5,
                y_max=0.5,
            )

            with Recorder(output_dir, run_id="wet-test", forbidden_zones=[wet_area]) as rec:
                rec.log_state(State(t=0.0, pose=Pose2D(x=1.5, y=0.0)))

            run = load_run(output_dir)

            try:
                assert_stays_outside_zone(run, "wet_area")
            except BehaviorAssertionError as error:
                export_failure_report(
                    run,
                    [error.failure],
                    report_path,
                    scenario=Scenario(
                        name="wet-test",
                        start=Pose2D(x=0.0, y=0.0),
                        goal=Pose2D(x=2.0, y=0.0),
                        forbidden_zones=[wet_area],
                        expected_behavior="Stay outside the wet_area zone.",
                    ),
                )

            report = report_path.read_text(encoding="utf-8")
            self.assertIn("EmbodiedTrace Failure Report", report)
            self.assertIn("Expected Behavior", report)
            self.assertIn("Actual Behavior", report)
            self.assertIn("Robot entered forbidden zone", report)
            self.assertIn("first_violation_t: 0.0", report)
            self.assertIn("Suggested Debugging Steps", report)


if __name__ == "__main__":
    unittest.main()
