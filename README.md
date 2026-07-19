# EmbodiedTrace

EmbodiedTrace is an early-stage local-first Python toolkit for recording,
replaying, testing, and debugging simple robot motion runs.

The first goal is a small 2D simulation workflow: record a run, replay it, run
behavior assertions, and generate a failure report.

This project is experimental and under active development.

## Quick Start

```bash
python -m pip install -e .
python -m unittest
python examples/minimal_run.py
python examples/wet_area_failure.py
```

The example writes a small run to `examples/output/minimal-run/trace.json`, loads
it back, and checks that the robot reached its goal.

The wet area example writes a failed run to
`examples/output/wet-area-failure/trace.json` and a grounded markdown report to
`examples/output/wet-area-failure/report.md`.

The wet area demo reads its expected behavior from
`examples/wet_area_failure/scenario.json`, then records what actually happened
and reports the mismatch.

## Early Feedback

This project is still looking for problem-shaping feedback from robotics,
simulation, and autonomous-agent builders.

- [Devlog: Testing Robot Behavior With Traces](docs/devlog-001-testing-robot-behavior-with-traces.md)
- [Feedback request template](docs/feedback-request.md)
