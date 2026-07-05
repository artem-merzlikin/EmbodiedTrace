from pathlib import Path

from embodiedtrace import (
    BehaviorAssertionError,
    Pose2D,
    Recorder,
    Scenario,
    State,
    assert_goal_reached,
    assert_stays_outside_zone,
    export_failure_report,
    load_run,
)


scenario_path = Path(__file__).parent / "wet_area_failure" / "scenario.json"
output_dir = Path(__file__).parent / "output" / "wet-area-failure"
trace_path = output_dir / "trace.json"
report_path = output_dir / "report.md"

scenario = Scenario.load(scenario_path)

with Recorder(
    output_dir,
    scenario=scenario,
) as rec:
    rec.log_state(State(t=0.0, pose=scenario.start))
    rec.log_state(State(t=1.0, pose=Pose2D(x=1.0, y=0.0)))
    rec.log_state(State(t=2.0, pose=Pose2D(x=1.8, y=0.0)))
    rec.log_state(State(t=3.0, pose=Pose2D(x=2.3, y=0.0)))
    rec.log_state(State(t=4.0, pose=Pose2D(x=3.2, y=0.0)))
    rec.log_state(State(t=5.0, pose=Pose2D(x=4.0, y=0.0)))

run = load_run(output_dir)
failures = []

for check in (
    lambda: assert_goal_reached(run),
    lambda: assert_stays_outside_zone(run, "wet_area"),
):
    try:
        check()
    except BehaviorAssertionError as error:
        failures.append(error.failure)

export_failure_report(
    run,
    failures,
    report_path,
    trace_path=trace_path,
    scenario=scenario,
)

print(f"Recorded {len(run.states)} states to {trace_path}")
print(f"Detected {len(failures)} failure(s)")
print(f"Wrote failure report to {report_path}")
