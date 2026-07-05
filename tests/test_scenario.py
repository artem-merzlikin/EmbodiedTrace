import json
import tempfile
import unittest
from pathlib import Path

from embodiedtrace import Recorder, Scenario, State, load_run


class ScenarioTest(unittest.TestCase):
    def test_loads_scenario_and_recorder_uses_it(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            temp_path = Path(temp_dir)
            scenario_path = temp_path / "scenario.json"
            scenario_path.write_text(
                json.dumps(
                    {
                        "name": "test-scenario",
                        "start": {"x": 0.0, "y": 0.0},
                        "goal": {"x": 2.0, "y": 0.0},
                        "forbidden_zones": [
                            {
                                "name": "wet_area",
                                "x_min": 1.0,
                                "x_max": 1.5,
                                "y_min": -0.5,
                                "y_max": 0.5,
                            }
                        ],
                    }
                ),
                encoding="utf-8",
            )

            scenario = Scenario.load(scenario_path)
            output_dir = temp_path / "run"

            with Recorder(output_dir, scenario=scenario) as rec:
                rec.log_state(State(t=0.0, pose=scenario.start))

            run = load_run(output_dir)

            self.assertEqual(run.run_id, "test-scenario")
            self.assertEqual(run.goal, scenario.goal)
            self.assertEqual(run.forbidden_zones[0].name, "wet_area")


if __name__ == "__main__":
    unittest.main()
