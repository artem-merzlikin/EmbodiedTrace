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
```

The example writes a small run to `examples/output/minimal-run/trace.json`, loads
it back, and checks that the robot reached its goal.
