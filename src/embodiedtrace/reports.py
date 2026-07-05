from __future__ import annotations

from math import hypot
from pathlib import Path

from .assertions import Failure
from .run import Run


def export_failure_report(
    run: Run,
    failures: list[Failure],
    output_path: str | Path,
    trace_path: str | Path | None = None,
) -> Path:
    report_path = Path(output_path)
    report_path.parent.mkdir(parents=True, exist_ok=True)

    lines = [
        "# EmbodiedTrace Failure Report",
        "",
        f"Run: `{run.run_id}`",
        f"States recorded: {len(run.states)}",
    ]

    if trace_path is not None:
        lines.append(f"Trace file: `{trace_path}`")

    if run.goal is not None and run.states:
        final_pose = run.final_state.pose
        distance = hypot(final_pose.x - run.goal.x, final_pose.y - run.goal.y)
        lines.extend(
            [
                "",
                "## Goal",
                "",
                f"- Expected: x={run.goal.x:.2f}, y={run.goal.y:.2f}",
                f"- Final pose: x={final_pose.x:.2f}, y={final_pose.y:.2f}",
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
