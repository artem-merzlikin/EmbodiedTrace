from __future__ import annotations

from math import hypot
from pathlib import Path

from .assertions import Failure
from .run import Run
from .scenario import Scenario


def export_failure_report(
    run: Run,
    failures: list[Failure],
    output_path: str | Path,
    trace_path: str | Path | None = None,
    scenario: Scenario | None = None,
) -> Path:
    report_path = Path(output_path)
    report_path.parent.mkdir(parents=True, exist_ok=True)

    lines = [
        "# EmbodiedTrace Failure Report",
        "",
        "## Summary",
        "",
        f"- Run: `{run.run_id}`",
        f"- Result: {'failed' if failures else 'passed'}",
        f"- States recorded: {len(run.states)}",
    ]

    if trace_path is not None:
        lines.append(f"- Trace file: `{trace_path}`")

    if scenario is not None:
        lines.extend(["", "## Scenario", "", f"- Name: `{scenario.name}`"])
        if scenario.description:
            lines.append(f"- Description: {scenario.description}")

    lines.extend(["", "## Expected Behavior", "", _describe_expected_behavior(run, scenario)])

    if run.states:
        final_pose = run.final_state.pose
        lines.extend(
            [
                "",
                "## Actual Behavior",
                "",
                f"- Final pose: x={final_pose.x:.2f}, y={final_pose.y:.2f}",
            ]
        )

        goal = run.goal or (scenario.goal if scenario is not None else None)
        if goal is not None:
            distance = hypot(final_pose.x - goal.x, final_pose.y - goal.y)
            lines.extend(
                [
                    f"- Goal: x={goal.x:.2f}, y={goal.y:.2f}",
                    f"- Final distance to goal: {distance:.3f}",
                ]
            )

    lines.extend(["", "## Failed Assertions", ""])
    if failures:
        for failure in failures:
            lines.append(f"### {failure.check}")
            lines.append("")
            lines.append(failure.message)
            if failure.evidence:
                lines.append("")
                lines.append("Evidence:")
                for key, value in failure.evidence.items():
                    lines.append(f"- {key}: {value}")
            lines.append("")
    else:
        lines.append("No failed assertions.")
        lines.append("")

    if failures:
        lines.extend(["## Suggested Debugging Steps", ""])
        for step in _suggest_debugging_steps(failures):
            lines.append(f"- {step}")
        lines.append("")

    if run.forbidden_zones:
        lines.extend(["## Forbidden Zones", ""])
        for zone in run.forbidden_zones:
            lines.append(
                f"- {zone.name}: x=[{zone.x_min}, {zone.x_max}], "
                f"y=[{zone.y_min}, {zone.y_max}]"
            )
        lines.append("")

    report_path.write_text("\n".join(lines), encoding="utf-8")
    return report_path


def _describe_expected_behavior(run: Run, scenario: Scenario | None) -> str:
    if scenario is not None and scenario.expected_behavior:
        return scenario.expected_behavior

    parts = []
    if run.goal is not None:
        parts.append(f"Reach the goal at x={run.goal.x:.2f}, y={run.goal.y:.2f}.")
    if run.forbidden_zones:
        zone_names = ", ".join(zone.name for zone in run.forbidden_zones)
        parts.append(f"Stay outside forbidden zone(s): {zone_names}.")
    return " ".join(parts) if parts else "No expected behavior was provided."


def _suggest_debugging_steps(failures: list[Failure]) -> list[str]:
    steps = []
    checks = {failure.check for failure in failures}

    if "stays_outside_zone" in checks:
        steps.extend(
            [
                "Inspect the planned path around the forbidden zone.",
                "Check whether the planner treats the forbidden zone as a hard constraint.",
                "Add a regression test that fails if future runs enter this zone.",
            ]
        )

    if "goal_reached" in checks:
        steps.extend(
            [
                "Compare the final pose with the expected goal pose.",
                "Check whether the run stopped early or used an incorrect goal.",
            ]
        )

    return steps or ["Inspect the trace and compare expected behavior with actual states."]
