# ITQEC 101 — Learning to Think Geometrically

**Working course:** Introduction to Quantum Information Technology and Error Correction  
**Format:** Five instructional units; proposed undergraduate elective  
**Credits:** 3 proposed; institutional workload review required  
**Prerequisites:** Basic Python or equivalent programming and introductory algebra; complex numbers, vectors, matrices and probability introduced or reviewed as needed.

This is a development syllabus, not an approved offering.

## Course purpose

Students learn to translate geometric reasoning about mathematical objects into reproducible computations and apply that reasoning to elementary quantum information and error correction.

## Measurable outcomes

By the end of the course, students should be able to:

- Calculate vector norms, inner products and simple projections, and explain coordinate dependence versus invariance.
- Represent a single-qubit pure state and distinguish its ray from its coordinate representative.
- Apply basic gates, verify unitarity and predict simple measurement probabilities.
- Explain an explicitly modeled disturbance and calculate distinguishability of code/error subspaces.
- Implement and verify a three-qubit bit-flip code, identify a failure mode and communicate the limitations.

## Unit sequence

| Unit | Topic and core question | Lab/project | Assessment |
|---|---|---|---|
| 1 — Mathematical structure | What is an object, relation or invariant? Real vectors, norms, bases, rotations | Basis change and norm checks | Derivation and terminology |
| 2 — Quantum state geometry | How can complex amplitudes encode information? Normalization, ray equivalence, overlap, measurement | Compute state overlaps and visualize the Bloch sphere | Explain global versus relative phase |
| 3 — Transformation | What does an operator preserve? Pauli gates, Hadamard, tensor products and simple circuits | Verify gate action and unitarity | Circuit and transformation exercises |
| 4 — Disturbance and encoding | How can a code separate error effects geometrically? Bit flips, phase flips, code spaces and parity syndrome | [Lab 001: code subspaces](../../labs/001-code-subspaces/README.md) | Verify ideal bit-flip recovery and show a counterexample |
| 5 — Recovery and scientific verification | When is recovery possible, and what is the evidence? Recovery scope, assumptions, baseline, limiting cases | Extend the laboratory to a specified noise model | Reproducible portfolio and oral/written explanation |

## Proposed assessments

| Component | Weight |
|---|---:|
| Mathematical exercises | 20% |
| Laboratory notebooks | 35% |
| Discussions and explanations | 15% |
| Final computational project | 30% |

Final project rubric: mathematical validity (30%), correct and reproducible implementation (30%), verification and limitations (25%), clarity and accessibility (15%).

The final report should distinguish what was derived from what was numerically checked. Students should receive credit for identifying failures, not only for positive results.

## Required material to develop

Original readings, visual explanations with accessible alternatives, lecture slides, worked examples, guided lab instructions, assignments, rubrics, quiz bank, examination, instructor notes, software setup guide and accessible alternatives. Lab 001 is an initial prototype; remaining labs and full assessments are planned.

External reading suggestions are listed in [academic references](../../docs/REFERENCES.md). No original SEFI theory is required.
