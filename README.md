# KCP Commons

**Open, interoperable, and accountable knowledge claims.**

> **Status: Proposed open-source research project, pre-release.** The Knowledge Claim Packet (KCP) is a research concept, not an adopted standard, certified truth mechanism, or production-ready implementation. This repository is intended to develop and test the concept openly. Its proposed governance, licensing, and institutional collaborations are not yet approved.

## Why KCP Commons?

A claim can travel far beyond the paper, dataset, institution, or community in which it originated. Along the way, its supporting evidence, methods, geographic and temporal context, uncertainty, permissions, and governing authority may become difficult to recover.

**KCP Commons** investigates whether a consistent, machine-readable application profile can help a claim travel with enough information for others to inspect, interpret, challenge, revise, and responsibly reuse it.

The project **builds on prior work** in nanopublications, Semantic Web standards, evidence ontologies, and research-object packaging. It does not claim to invent atomic claims, provenance, cryptographic integrity, multi-source evidence, or decentralized publication.

Our central research question is:

**Does a consistently specified, governance-aware KCP profile measurably improve knowledge accountability and responsible reuse compared with capable implementations of existing approaches?**

## What is a Knowledge Claim Packet?

A proposed KCP associates an identifiable claim with relevant, inspectable information such as:

- **Assertion:** What is being claimed, and how it is represented.
- **Evidence:** Supporting, conflicting, or qualifying sources and their relationships.
- **Provenance:** Origin, authorship, derivation, methods, and transformations.
- **Context:** Definitions, scope, populations, timeframes, and limitations.
- **Assessment:** Domain-specific uncertainty or evidence-quality judgments, with attribution.
- **Rights and governance:** Licenses, reuse conditions, stewardship, and legitimate authority.
- **Lifecycle:** Review, challenge, revision, supersession, and retraction.

Not every field should necessarily be mandatory in every domain. Defining a minimal, interoperable core and justified extensions is part of the research.

**Verification is not truth.** A valid hash or signature can support integrity or attribution under stated assumptions; it cannot prove a scientific assertion correct, establish consent, or replace community judgment.

## Project goals

1. **Specify:** Develop an open, versioned KCP application profile using established standards where possible.
2. **Implement:** Provide a small, modular, vendor-neutral reference implementation.
3. **Compare:** Build a capable nanopublication baseline (**Baseline B**) and evaluate KCP against it using common tasks and datasets.
4. **Validate:** Publish machine-checkable conformance tests and reproducible results, including negative findings.
5. **Govern:** Develop transparent contribution practices that respect privacy, institutional authority, and Indigenous data sovereignty.

## Technical direction (proposed, not finalized)

| Concern | Existing foundation to evaluate |
| --- | --- |
| Atomic assertions | RDF and nanopublications |
| Provenance | W3C PROV-O |
| Evidence relationships | SEPIO and nanopublication extensions |
| Structural validation | SHACL |
| Interchange | RDF / JSON-LD |
| Usage policies | W3C ODRL |
| Research artifact packaging | RO-Crate and FAIR Digital Objects |
| Integrity | Trusty URIs and established signing mechanisms |

KCP should reuse these mechanisms before adding new vocabulary or infrastructure. The experimental conformance tests use Python, RDFLib, pySHACL, and pytest; the wider technical direction remains provisional.

## Development setup

The package targets Python 3.11 or newer. The proposed
[Profile v0.1](specification/kcp-profile-v0.1.md), its
[SHACL shapes](schemas/kcp-shapes.ttl), and
[synthetic examples](examples/README.md) are tested offline; there is no
production validator or packet-processing CLI. See the
[unreleased Phase 1 notes](RELEASE_NOTES.md) for limitations.

```sh
python -m pip install -e ".[dev]"
python -m pytest
```

The development and governance documents are provisional. Their presence does
not approve a license, contributor terms, or project decision-making process.
See [CONTRIBUTING.md](CONTRIBUTING.md), [GOVERNANCE.md](GOVERNANCE.md),
[SECURITY.md](SECURITY.md), the [draft charter](CHARTER.md), and the
[Phase 0 foundation decision](docs/decisions/0001-phase-0-foundation.md).

## Research approach

We will compare:

- **Baseline B:** A capable nanopublication implementation with relevant existing provenance, evidence, policy, and lifecycle features.
- **KCP-enhanced condition:** The same technical foundation with explicit profile requirements, validation rules, and documented workflows.

Both conditions should use equivalent claims, evidence, tasks, and evaluation settings. Candidate measures include claim-to-evidence traceability, conflict identification, contextual applicability, rights interpretation, governance preservation, interoperability, reviewer effort, and operational cost.

A proposed feasibility pilot would use approximately **50–100 appropriately licensed research claims**, subject to study-design review. These are planning targets, not a validated sample size or a completed experiment.

## Planned repository layout

The structure below is a roadmap; directories and tools should not be assumed to exist until committed.

```text
specification/     KCP profile, requirements, conformance rules
schemas/           JSON-LD contexts and SHACL shapes
src/kcp/           Reference implementation
tests/             Conformance and interoperability tests
examples/          Valid and invalid example packets
research/          Evidence matrix, bibliography, evaluation protocol
docs/             Architecture decisions and project documentation
.github/           Issue templates and contribution workflows
```

## Project stage and roadmap

| Stage | Intended output |
| --- | --- |
| Foundation | Charter, licensing decision, contribution and security policies |
| Profile v0.1 | Minimal required fields, extensions, validation criteria |
| Baseline B | Reproducible capable nanopublication implementation |
| KCP prototype | Same foundation with KCP profile constraints |
| Evaluation | Public test methods, results, limitations, and cost analysis |
| Research release | Revised specification and independent review |

**No public release, production-ready software, or research outcome is implied by this README.** Milestones and timing will be set with contributors.

## What is outside scope?

KCP Commons does not aim to create a universal truth score, replace existing Semantic Web standards, build a general-purpose knowledge marketplace, require blockchain, or centralize sensitive evidence. Open-source software does **not** mean all knowledge processed by that software is open data.

## Governance and contributions

KCP Commons is proposed as an independent, community-developed initiative. **Jason Kronemeyer** is the proposed founding steward; maintainer appointments, decision rules, and any institutional roles remain to be agreed.

We welcome critical review from researchers, developers, librarians, data stewards, standards contributors, and communities whose knowledge-governance requirements are implicated. Early contributions can include:

- Identifying prior art or challenging a claimed research gap.
- Reviewing the minimum profile and standards mappings.
- Proposing reproducible conformance and interoperability tests.
- Examining accessibility, licensing, privacy, and governance assumptions.
- Contributing examples using appropriately licensed, nonsensitive data.

Initial contribution, governance, conduct, and security documents are available for review, but remain **provisional** and are not an approved or fully operational project process. Until maintainers resolve ownership, licensing, and governance, contributions must not be understood as accepted under any particular license or decision-making authority.

Changes to normative requirements should document rationale, prior art, compatibility impact, and validation criteria. Negative or inconclusive findings belong in the public research record.

## Licensing (proposal)

The [draft charter](CHARTER.md) recommends **MPL-2.0 for software** and
proposes **CC BY 4.0 for original specifications and documentation** where
the necessary rights are available. **CC0 for public test data**, only where
the rights holders have authority to dedicate it, remains an option. These
choices are **not final**. The project must confirm ownership, contributor
permissions, and compatibility before adopting licenses or releasing
licensed code or materials.

Community-controlled, sensitive, or third-party evidence retains its own rights and governance conditions. No repository license overrides those conditions.

## Research provenance and attribution

KCP Commons builds upon nanopublications and related research, including work on Trusty URIs, SEPIO, RO-Crate, FAIR Digital Objects, W3C PROV-O, and ODRL. The provisional [16-requirement evidence matrix](research/evidence-matrix/KCP_Research_Evidence_and_Requirements_Matrix_v0.1.md) is a working research instrument, not proof of KCP's novelty or effectiveness. The separate selected annotated bibliography is not yet present.

Public project documents should cite original scholarship and distinguish published findings, implementation choices, and untested hypotheses. Bibliographic discrepancies and unresolved questions should remain visible until verified.

## Institutional independence

KCP Commons is **not presented as an official Quello Center or Michigan State University project**. Academic collaboration, sponsorship, governance participation, and use of institutional names require separate agreement. CDI, DOIN, and other initiatives may become collaborators or adopters without controlling the shared specification.

## First decisions to make

1. Confirm the project name and initial repository ownership.
2. Approve a licensing and contributor-rights policy.
3. Adopt a lightweight governance charter and appoint initial maintainers.
4. Freeze a small KCP Profile v0.1 proposal and define a fair Baseline B.
5. Publish the first reproducible conformance fixtures before claiming performance benefits.

---

**Project principle:** Build in the open, reuse existing standards, preserve legitimate authority, and test every claimed improvement.
