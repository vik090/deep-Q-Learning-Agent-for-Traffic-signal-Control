import importlib.util
import sys
import unittest
from pathlib import Path
from unittest.mock import Mock, patch


class SwitchTest(unittest.TestCase):
    def test_cost_belongs_to_switching_action(self):
        traci = Mock()
        traci.simulation.getArrivedNumber.return_value = 0
        path = Path(__file__).resolve().parents[1] / "TLCS" / "training_simulation.py"
        spec = importlib.util.spec_from_file_location("training_simulation", path)
        module = importlib.util.module_from_spec(spec)
        with patch.dict(sys.modules, {"traci": traci}):
            spec.loader.exec_module(module)

        memory = Mock()
        sim = module.Simulation(Mock(), memory, Mock(), [], 0.9, 4, 1, 0, 4, 2, 0)
        sim._choose_action = Mock(side_effect=[0, 1, 1, 0])
        sim._get_state = Mock(side_effect=["a", "b", "c", "d"])
        sim._collect_waiting_times = Mock(return_value=0)
        sim._get_queue_length = Mock(return_value=0)
        sim._set_green_phase = Mock()
        sim._set_yellow_phase = Mock()
        sim.run(1, 0.0)
        samples = [c.args[0] for c in memory.add_sample.call_args_list]
        self.assertEqual(samples, [("a", 0, 0, "b"), ("b", 1, -10, "c"), ("c", 1, 0, "d")])
