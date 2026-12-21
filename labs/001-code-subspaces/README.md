# Lab 001 — Quantum error correction as subspace geometry

**Status:** Introductory prototype; standard three-qubit repetition code restricted to bit flips, ideal syndrome measurement and ideal correction.

## Question

Can a quantum state's encoded information remain recoverable even after the state has moved into a different, orthogonal subspace?

Let |ψ⟩ = α|0⟩ + β|1⟩, where |α|² + |β|² = 1. Encode it as α|000⟩ + β|111⟩.
A bit flip X on one physical qubit permutes basis states. Four two-dimensional subspaces (no error and a flip on each physical qubit) are spanned by disjoint pairs of orthonormal basis vectors. Their mutual orthogonality follows exactly from the computational basis inner products.

The parity values q₂ XOR q₁ and q₁ XOR q₀ identify these four subspaces. Measuring only these parities does not distinguish the two basis vectors within the selected subspace and therefore need not reveal the logical amplitudes. The corresponding correction maps the subspace back to the code.

In more advanced treatments this illustrates the Knill–Laflamme criterion for the specified error set. It does not imply correction of arbitrary errors.

## Run

Requires Python 3.10+ (standard library only); run from the repository root:

```shell
python3 labs/001-code-subspaces/lab.py
python3 -m unittest discover -s labs/001-code-subspaces -p 'test_*.py' -v
```

## Explore

1. Change the relative phase of the input amplitudes. Does ideal bit-flip recovery preserve both amplitudes?
2. Verify that every computational-basis index belongs to exactly one syndrome subspace.
3. Apply two bit flips. Why does the correction rule misidentify this disturbance?
4. Apply a phase flip to the encoded |+⟩ state. Why is the syndrome unchanged while logical-state fidelity becomes zero?
5. Explain why the script's limited test cases are illustrations of the exact subspace argument, not a proof of protection against arbitrary quantum noise or a model of a fault-tolerant physical circuit.

## Scope

The script uses pure-state vectors and ideal parity projections, not a noisy hardware simulation. It computes pure-state fidelity as squared overlap. No quantum-hardware performance or noise threshold is claimed.
