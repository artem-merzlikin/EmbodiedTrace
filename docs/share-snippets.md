# Share Snippets

Small, low-pressure posts for sharing the current state of EmbodiedTrace.

## LinkedIn / X

Robots can reach the goal and still behave incorrectly.

I am experimenting with EmbodiedTrace, a small local-first Python toolkit for
recording and testing simple robot motion runs.

The first demo is intentionally tiny:

- expected: reach goal without entering a forbidden wet area
- actual: reached the goal, but crossed the wet area
- output: trace.json + markdown failure report with evidence

I am trying to learn whether `record -> assertion -> failure report -> replay`
is a useful workflow for debugging robot/simulator behavior.

Repo: <https://github.com/artem-merzlikin/EmbodiedTrace>

## Discord / Slack

Hey, I am looking for early feedback on a small open-source robotics debugging
experiment.

EmbodiedTrace records simple robot motion runs, runs behavior assertions, and
generates a grounded failure report. The first demo catches a 2D robot that
reaches its goal but cuts through a forbidden wet area.

I am not trying to pitch this as finished. I am trying to understand how people
currently debug failed robot/simulator runs and whether this workflow is useful.

Repo: <https://github.com/artem-merzlikin/EmbodiedTrace>

Question: what failure mode would make this more realistic or useful?

## GitHub Discussion / Issue

I am looking for early feedback on the core workflow:

```text
scenario -> recorded trace -> behavior assertions -> failure report
```

The current demo is a simple 2D navigation failure. The robot reaches the goal,
but enters a forbidden wet area on the way there.

I would especially appreciate feedback on:

- whether the scenario format is understandable;
- whether the failure report contains the right evidence;
- what behavior assertion should come next;
- whether HTML replay should be prioritized before more assertions.
