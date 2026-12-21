# ITQEC
**Quantum Information Technology and Error Correction · A geometry-first educational initiative**

ITQEC is an independent curriculum-development project initiated by **Jason Duran Dutton**, an information technology student and independent researcher. Its objective is to teach students to reason about quantum information through **structure, geometry, transformations, invariants, noise and recovery**, and to translate that reasoning into rigorous, reproducible software.

[Educational approach](docs/EDUCATIONAL_PHILOSOPHY.md) · [Proposed academic pathway](curriculum/PROGRAM.md) · [First course](courses/ITQEC-101/SYLLABUS.md) · [Quantum recovery laboratory](labs/001-code-subspaces/README.md) · [Faculty collaboration proposal](docs/FACULTY_PROPOSAL.md)

## Geometric foundations of quantum information

A pure quantum state is represented by a ray in a complex Hilbert space. A quantum error-correcting code encodes logical information in a subspace of a larger space. The curriculum examines transformations of these spaces, the effects of noise, and recovery under specified error models.

| Concept | Geometry-first question | Computational activity |
|---|---|---|
| State | What is unchanged by a global phase? | Compare rays and overlaps |
| Operator | How does a transformation act on the state space? | Test norm and inner-product preservation |
| Information | Which states or subspaces can be distinguished? | Compute overlaps and projections |
| Noise | What does a disturbance change or leave intact? | Model specified quantum channels |
| Error correction | Can error effects be distinguished without learning the encoded state? | Construct syndrome subspaces |
| Recovery | Which operation best preserves logical information? | Compare recovery channels against a defined metric |

```mermaid
flowchart LR
    A["Observe structure"] --> B["Identify relationships"]
    B --> C["Formalize"]
    C --> D["Implement"]
    D --> E["Verify and challenge"]
    E --> F["Investigate"]
    F --> A
```

## Introductory laboratory: three-qubit bit-flip code

Logical information is encoded in the two-dimensional subspace spanned by |000⟩ and |111⟩. A single bit flip moves the state into one of three distinguishable, orthogonal error subspaces.

| Error | Image of code subspace | Parity syndrome (q₂⊕q₁, q₁⊕q₀) |
|---|---|---|
| None | span of 000, 111 | 00 |
| X on q₂ | span of 100, 011 | 10 |
| X on q₁ | span of 010, 101 | 11 |
| X on q₀ | span of 001, 110 | 01 |

The syndrome identifies the error class rather than revealing the logical amplitudes. The introductory lab uses pure Python to verify recovery and demonstrate why the code **does not** protect against arbitrary phase errors or multiple bit flips.

**[Run Lab 001 — Code subspaces and their geometry →](labs/001-code-subspaces/README.md)**

## Proposed academic pathway

| Stage | Intended educational outcome |
|---|---|
| Undergraduate elective — ITQEC 101 | Teach geometric thinking and basic quantum error correction through computation |
| Undergraduate concentration | Develop foundations in quantum information, programming, noise and recovery |
| Graduate certificate | Prepare students for advanced QEC software and analysis |
| Proposed 36-credit master's program | Develop mathematically rigorous quantum information and recovery engineering expertise |
| Research pathway | Support open-ended, independently verifiable research |

The [graduate curriculum](curriculum/PROGRAM.md) contains a provisional twelve-course sequence. The [first course syllabus](courses/ITQEC-101/SYLLABUS.md) is a five-unit introductory design for faculty review.

## Research applications

The initiative is inspired by the geometric reasoning and verification practices of the [SEFI Research Programme](https://github.com/JasonSEFIDEFI/Research), including its public [geometry-dependent quantum recovery work](https://github.com/JasonSEFIDEFI/Research/blob/main/QUANTUM-RECOVERY.md).

Established quantum information science is the instructional foundation. The referenced geometry-dependent quantum recovery work uses standard quantum mechanics and does not depend on the original SEFI, GWFM or DEFI physical hypotheses. It is suitable for examination as a separate, model-specific mathematical and computational research case study. Optional foundational research is distinct from the core curriculum.

## Faculty and student collaboration

The immediate objective is to develop an academically sound introductory course and invite faculty and student collaborators to critique, extend and evaluate the educational approach.

- [Faculty-facing proposal and pilot plan](docs/FACULTY_PROPOSAL.md)
- [Development roadmap and review gates](ROADMAP.md)
- [External reading and academic foundations](docs/REFERENCES.md)
- [Contributing and evidence standards](CONTRIBUTING.md)

**Status:** Foundational proposal and prototype lab. Course numbers, credit hours, credentials and degree title are working proposals; materials are not yet faculty-reviewed, accredited or approved by American InterContinental University or any other institution. A future license for educational and software materials is to be selected explicitly before broad reuse is encouraged.
