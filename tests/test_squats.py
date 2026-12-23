import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "1_project_ai_gym_tracker"))
from squat_counter import SquatCounter


class TestSquats(unittest.TestCase):
    def test_starting_low(self):
        counter = SquatCounter()
        for angle in (80, 169, 90):
            self.assertEqual(counter.update(angle), 0)

    def test_hold_and_repeat(self):
        counter = SquatCounter()
        angles = (170, 155, 90, 85, 100, 89, 175, 90)
        self.assertEqual([counter.update(a) for a in angles], [0, 0, 1, 1, 1, 1, 1, 2])
