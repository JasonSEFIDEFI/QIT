"""Ideal three-qubit bit-flip code: orthogonal syndrome subspaces."""
from math import sqrt
from typing import Sequence

State = tuple[complex, ...]
# Physical bit indices 0,1,2 refer to q0 (rightmost), q1, q2.
CORRECTION = {"00": 0, "10": 4, "11": 2, "01": 1}


def encode(alpha: complex, beta: complex) -> State:
    if abs(abs(alpha)**2 + abs(beta)**2 - 1) > 1e-12:
        raise ValueError("Input amplitudes must define a normalized state")
    return (alpha, 0j, 0j, 0j, 0j, 0j, 0j, beta)


def flip(state: Sequence[complex], mask: int) -> State:
    if len(state) != 8 or not 0 <= mask < 8:
        raise ValueError("Expected a three-qubit state and a valid X mask")
    return tuple(state[i ^ mask] for i in range(8))


def syndrome(index: int) -> str:
    q2, q1, q0 = (index >> 2) & 1, (index >> 1) & 1, index & 1
    return f"{q2 ^ q1}{q1 ^ q0}"


def project(state: Sequence[complex], outcome: str) -> tuple[float, State]:
    """Return ideal syndrome probability and normalized conditional state."""
    if len(state) != 8 or outcome not in CORRECTION:
        raise ValueError("Invalid state or syndrome")
    selected = tuple(a if syndrome(i) == outcome else 0j
                     for i, a in enumerate(state))
    p = sum(abs(a)**2 for a in selected)
    return p, tuple(a / sqrt(p) for a in selected) if p else selected


def recover(state: Sequence[complex], outcome: str) -> State:
    """Ideal conditional recovery for a nonzero-probability syndrome."""
    p, conditional = project(state, outcome)
    if p == 0:
        raise ValueError("Outcome has zero probability")
    return flip(conditional, CORRECTION[outcome])


def fidelity(a: Sequence[complex], b: Sequence[complex]) -> float:
    """Squared overlap of normalized vectors."""
    if len(a) != len(b):
        raise ValueError("Vectors must have equal length")
    return abs(sum(x.conjugate() * y for x, y in zip(a, b)))**2


def phase_flip(state: Sequence[complex], bit: int) -> State:
    if len(state) != 8 or not 0 <= bit < 3:
        raise ValueError("Invalid state or bit")
    return tuple(-a if i & (1 << bit) else a
                 for i, a in enumerate(state))


def main() -> None:
    logical = encode(1 / sqrt(2), 1j / sqrt(2))
    print("Syndrome subspaces (computational basis):")
    for s in CORRECTION:
        print(f"  {s}: {[format(i, '03b') for i in range(8) if syndrome(i) == s]}")
    print("\nSpecified correctable errors:")
    for s, mask in CORRECTION.items():
        disturbed = flip(logical, mask)
        probability, _ = project(disturbed, s)
        print(f"  X mask={mask:03b}: syndrome={s}, "
              f"p={probability:.6f}, recovery fidelity={fidelity(logical, recover(disturbed, s)):.6f}")
    plus = encode(1 / sqrt(2), 1 / sqrt(2))
    double = flip(encode(1, 0), 3)
    print("\nLimitation examples:")
    print("  Two bit flips on logical |0>: fidelity="
          f"{fidelity(encode(1, 0), recover(double, '10')):.6f}")
    print("  One phase flip on logical |+>: fidelity="
          f"{fidelity(plus, recover(phase_flip(plus, 0), '00')):.6f}")


if __name__ == "__main__":
    main()
