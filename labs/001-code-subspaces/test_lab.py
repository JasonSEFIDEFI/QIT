import unittest
from math import sqrt

from lab import CORRECTION, encode, fidelity, flip, phase_flip, project, recover, syndrome


class CodeGeometryTests(unittest.TestCase):
    def test_partition(self):
        spaces = [{i for i in range(8) if syndrome(i) == s} for s in CORRECTION]
        self.assertEqual([len(space) for space in spaces], [2] * 4)
        self.assertEqual(set.union(*spaces), set(range(8)))
        for i, a in enumerate(spaces):
            for b in spaces[i + 1:]:
                self.assertFalse(a & b)

    def test_bit_flip_recovery(self):
        states = [(1, 0), (0, 1), (1 / sqrt(2), 1 / sqrt(2)),
                  (1 / sqrt(2), 1j / sqrt(2)), (sqrt(0.3), -1j * sqrt(0.7))]
        for a, b in states:
            logical = encode(a, b)
            for s, mask in CORRECTION.items():
                corrupted = flip(logical, mask)
                for outcome in CORRECTION:
                    p, _ = project(corrupted, outcome)
                    self.assertAlmostEqual(p, float(outcome == s))
                self.assertAlmostEqual(fidelity(logical, recover(corrupted, s)), 1)

    def test_double_flip_failure(self):
        zero = encode(1, 0)
        self.assertAlmostEqual(fidelity(zero, recover(flip(zero, 3), "10")), 0)

    def test_phase_flip_failure(self):
        plus = encode(1 / sqrt(2), 1 / sqrt(2))
        corrupted = phase_flip(plus, 0)
        self.assertAlmostEqual(project(corrupted, "00")[0], 1)
        self.assertAlmostEqual(fidelity(plus, recover(corrupted, "00")), 0)


if __name__ == "__main__":
    unittest.main()
