# Testing Robot Behavior With Traces

Robots can reach the goal and still behave incorrectly.

I am experimenting with EmbodiedTrace, a small local-first Python toolkit for
recording, testing, and debugging simple robot motion runs. The project is very
early, but the first demo captures the core idea:

> record what the robot did, compare it with expected behavior, and generate a
> grounded failure report.

## The Tiny Demo

The current demo is intentionally simple. A 2D robot is expected to move from a
start pose to a goal pose without entering a forbidden wet area.

Expected behavior:

```text
Reach the goal at x=4.00, y=0.00 without entering the wet_area forbidden zone.
```

Actual behavior:

```text
The robot reaches the goal, but cuts through the wet_area on the way there.
```

That distinction matters. In many robot and embodied-agent workflows, a run can
look successful if you only check the final state. But behavior-level failures
often happen along the path.

## What EmbodiedTrace Records

The demo records a small trace:

```json
{
  "run_id": "wet-area-failure",
  "goal": {"x": 4.0, "y": 0.0, "theta": 0.0},
  "forbidden_zones": [
    {
      "name": "wet_area",
      "x_min": 1.4,
      "x_max": 2.6,
      "y_min": -0.5,
      "y_max": 0.5
    }
  ],
  "states": [
    {"t": 0.0, "pose": {"x": 0.0, "y": 0.0, "theta": 0.0}},
    {"t": 1.0, "pose": {"x": 1.0, "y": 0.0, "theta": 0.0}},
    {"t": 2.0, "pose": {"x": 1.8, "y": 0.0, "theta": 0.0}},
    {"t": 3.0, "pose": {"x": 2.3, "y": 0.0, "theta": 0.0}},
    {"t": 4.0, "pose": {"x": 3.2, "y": 0.0, "theta": 0.0}},
    {"t": 5.0, "pose": {"x": 4.0, "y": 0.0, "theta": 0.0}}
  ]
}
```

Then it runs behavior assertions:

```python
assert_goal_reached(run)
assert_stays_outside_zone(run, "wet_area")
```

The first check passes. The second check fails.

## The Failure Report

EmbodiedTrace generates a markdown report with grounded evidence:

```text
Robot entered forbidden zone 'wet_area' at t=2.00s.

Evidence:
- first_violation_t: 2.0
- first_violation_x: 1.8
- first_violation_y: 0.0
- samples_inside: 2
```

This is the small product promise I want to test:

> Can a trace plus behavior assertions make failed robot behavior easier to
> reproduce, inspect, and explain?

## What This Is Not

EmbodiedTrace is not trying to be a robot simulator, a robotics foundation
model, a cloud observability product, or an enterprise deployment gate.

For now, it is a small educational/local developer tool for simple 2D motion
runs.

The longer-term question is whether this kind of workflow could become useful
for debugging more realistic robot traces: logs from simulators, robotics
datasets, or eventually real robot runs.

## What I Want Feedback On

I am especially interested in three questions:

1. Do you currently debug robot or simulator runs with traces, logs, screenshots,
   custom scripts, or notebooks?
2. Would a workflow like `record -> assertion -> failure report -> replay` help
   in your own robotics/simulation work?
3. What failure mode would be more useful than this toy wet-area example?

Repository:

<https://github.com/artem-merzlikin/EmbodiedTrace>
