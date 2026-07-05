import tempfile
import unittest
from pathlib import Path

from embodiedtrace import Pose2D, Recorder, State, assert_goal_reached, load_run


class MinimalRunTest(unittest.TestCase):
    def test_records_loads_and_checks_goal(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            output_dir = Path(temp_dir) / "run"
            goal = Pose2D(x=2.0, y=0.0)

            with Recorder(output_dir, run_id="test-run", goal=goal) as rec:
                rec.log_state(State(t=0.0, pose=Pose2D(x=0.0, y=0.0)))
                rec.log_state(State(t=1.0, pose=Pose2D(x=1.0, y=0.0)))
                rec.log_state(State(t=2.0, pose=Pose2D(x=2.0, y=0.0)))

            run = load_run(output_dir)

            self.assertEqual(run.run_id, "test-run")
            self.assertEqual(len(run.states), 3)
            assert_goal_reached(run)

    def test_goal_assertion_fails_when_final_pose_is_too_far(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            output_dir = Path(temp_dir) / "run"

            with Recorder(output_dir, run_id="failed-run", goal=Pose2D(x=5.0, y=0.0)) as rec:
                rec.log_state(State(t=0.0, pose=Pose2D(x=0.0, y=0.0)))

            run = load_run(output_dir)

            with self.assertRaisesRegex(AssertionError, "Goal not reached"):
                assert_goal_reached(run)


if __name__ == "__main__":
    unittest.main()
