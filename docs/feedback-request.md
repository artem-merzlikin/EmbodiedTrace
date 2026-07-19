# Feedback Request

Use this when asking robotics, ROS, simulation, or autonomous-agent builders for
feedback. The goal is to learn how they debug failures, not to pitch the project
as finished.

## Short Message

Hi, I am building a small open-source Python toolkit called EmbodiedTrace for
recording and testing simple robot motion runs.

The first demo is tiny: a 2D robot reaches its goal but violates a forbidden wet
area. The tool records the trace, runs behavior assertions, and generates a
markdown failure report with evidence.

I am trying to learn whether this kind of `record -> assertion -> failure report`
workflow is actually useful for people who debug robot or simulator behavior.

Could I ask you 2-3 quick questions about how you currently debug failed runs?

Repo: <https://github.com/artem-merzlikin/EmbodiedTrace>

## Questions To Ask

1. When a robot or simulator run fails, what do you inspect first?
2. Do you currently use logs, plots, screenshots, notebooks, replay tools, test
   assertions, or something else?
3. What kind of behavior failure is painful to diagnose?
4. Would a local trace plus markdown failure report be useful, or would you need
   a visual replay first?
5. What format would be easiest for you to try: Python API, CLI, CSV import,
   ROS bag adapter, notebook example, or browser replay?
6. What would make this feel credible instead of like a toy?

## Who To Ask First

- Robotics club members
- Students working with mobile robots or simple simulators
- ROS/Nav2 learners
- People building toy autonomous-agent environments
- Simulation hobbyists who already write Python
- Robotics engineers willing to give early conceptual feedback

Avoid asking for enterprise buyer feedback at this stage. The current project is
too early for that conversation.
