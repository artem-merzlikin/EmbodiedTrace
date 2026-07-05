from pathlib import Path

from embodiedtrace import Pose2D, Recorder, State, assert_goal_reached, load_run


output_dir = Path(__file__).parent / "output" / "minimal-run"
goal = Pose2D(x=3.0, y=0.0)

with Recorder(output_dir, run_id="minimal-run", goal=goal) as rec:
    rec.log_state(State(t=0.0, pose=Pose2D(x=0.0, y=0.0)))
    rec.log_state(State(t=1.0, pose=Pose2D(x=1.0, y=0.0)))
    rec.log_state(State(t=2.0, pose=Pose2D(x=2.0, y=0.0)))
    rec.log_state(State(t=3.0, pose=Pose2D(x=3.0, y=0.0)))

run = load_run(output_dir)
assert_goal_reached(run)

print(f"Recorded {len(run.states)} states to {output_dir / 'trace.json'}")
