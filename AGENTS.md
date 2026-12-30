# GitHub Copilot Agent Instructions: KCP Commons

## Mission and boundaries
Build **KCP Commons** as an open, standards-based research repository for a proposed Knowledge Claim Packet (KCP) application profile. The project asks whether consistent packaging of evidence, provenance, context, rights, and governance improves responsible reuse compared with a capable nanopublication baseline.

KCP is **not** an adopted standard, a truth certification system, or a production platform. Do not claim novelty for atomic assertions, provenance, integrity hashes, multi-source evidence, decentralized publishing, or existing lifecycle mechanisms. Do not claim Quello Center or Michigan State University sponsorship. Keep these statements visible in the README and docs.

**Do not** publish, push, merge, change repository visibility, choose final licensing, contact external services, or upload datasets without explicit maintainer authorization. Work in reviewable branches and propose pull requests. Never use secrets, personal data, Tribal/community-governed knowledge, or copyrighted full-text research papers as test fixtures without appropriate rights and governance approval.

## Read before coding
1. `README.md` and the founding KCP Commons charter, if present.
2. `research/evidence-matrix/` and `research/bibliography/`, if present.
3. Existing code, tests, configuration, and architectural decision records.
4. Existing project governance and licensing files.

If referenced files are absent, create a clearly labeled placeholder or issue; **do not fabricate their contents or claim they have been approved**. Record assumptions in `docs/decisions/` and identify unresolved choices in the pull request.

## Architecture constraints
- **Standards first:** use RDF named graphs and nanopublication conventions for atomic assertions; reuse W3C PROV-O for provenance; consider SEPIO for evidence relations, SHACL for validation, JSON-LD for interchange, ODRL for usage policy expression, and RO-Crate/FDO mappings for packaging.
- Prefer a **minimal interoperable profile** with optional extensions over a new universal ontology.
- Keep claim assertion, evidence relationship, provenance, publication metadata, contextual limitations, rights, and governance events semantically distinct.
- **Verification is not truth:** hashes/signatures check integrity or attribution under assumptions; they do not establish scientific correctness, evidence quality, consent, or legal authority.
- **Policy expression is not enforcement:** never claim ODRL or metadata automatically enforces licenses or community governance.
- Sensitive evidence must remain in governed repositories; public packets may contain references, not the underlying protected data.
- No mandatory blockchain, cloud vendor, hosted service, or external API. Favor offline and deterministic tests.
- Do not invent namespaces or claim interoperability without explicit mapping and tests. Version any experimental vocabulary and document its status.

## Proposed implementation stack
Start small with Python 3.11+ (record the exact supported versions in `pyproject.toml`), `rdflib`, `pyshacl`, and `pytest`. Use type hints, straightforward modules, and pinned or bounded dependencies. Do not introduce a database server, web UI, agent framework, blockchain, or complex orchestration for the first milestone.

Suggested repository layout:

```text
.github/workflows/       CI and security checks
.github/ISSUE_TEMPLATE/  Scoped task templates
specification/           Profile, requirements, conformance rules
schemas/                 SHACL shapes and JSON-LD context
src/kcp/                 Python library and CLI
tests/                   Unit, conformance, round-trip, negative tests
examples/                Public synthetic valid/invalid examples
research/                Bibliography, evidence matrix, evaluation protocol
docs/decisions/           Architecture decision records
```

## Work in small phases
### Phase 0: Repository foundation
- Preserve the existing README; update only inconsistencies or missing navigation.
- Add `pyproject.toml`, `src/kcp/__init__.py`, `tests/`, `.gitignore`, `CONTRIBUTING.md`, `GOVERNANCE.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md`, `CITATION.cff`, and basic CI.
- Mark governance, copyright ownership, and license choices **provisional** until approved. Do not insert a final `LICENSE` that implies approval. Explain this clearly in the PR.
- Add a minimal `pytest` smoke test and a documented local setup/test command.

### Phase 1: Minimal profile proposal
- Write `specification/kcp-profile-v0.1.md` with requirement IDs mapped to R01-R16 where applicable.
- Define an explicit **minimum** profile: assertion identifier, assertion graph, provenance reference, evidence relation(s), contextual applicability, and metadata describing rights/governance status. Distinguish required, optional, and conditional fields; unresolved choices should be labeled **PROPOSED**.
- Define example shapes in `schemas/kcp-shapes.ttl` with validation messages. Prefer reuse of established predicates. Avoid requiring a claim to have supporting evidence when the packet represents a challenge, refutation, or an unsupported claim; specify evidence status instead.
- Include a tiny, clearly synthetic corpus with positive and negative cases.

### Phase 2: Reference implementation
- Implement `validate`, `inspect`, and `export` operations with an offline CLI, for example `python -m kcp validate examples/valid/example.trig`.
- Use RDF/TriG as a first-class serialization; add JSON-LD export only if round-trip semantics are preserved and tested.
- Preserve named graph boundaries, identifiers, provenance, evidence relation types, and status on export/import.
- Return machine-readable diagnostics and meaningful exit codes. Invalid inputs must fail safely without uncaught exceptions or silent data loss.
- Do not implement signing until canonicalization and threat-model choices are documented and reviewed.

### Phase 3: Fair Baseline B and evaluation
- Implement or document a **capable** nanopublication baseline that includes relevant existing extensions. Do not strip features merely to make KCP look better.
- Use the same synthetic or appropriately licensed corpus, tasks, and evaluation environment for both conditions.
- Define measures for evidence traceability, conflict identification, context preservation, rights/governance interpretation, interoperability, human review effort, and cost.
- Publish evaluation scripts, fixture provenance, expected outputs, and limitations. Do not assert performance gains until measured.

## Quality gates for every PR
1. Explain scope, changed files, assumptions, open decisions, and the related requirement IDs.
2. Add tests for new behavior and negative/edge cases. Test malformed RDF, missing context, conflicting evidence, retraction, and restrictive rights metadata as applicable.
3. Run formatting, static checks, `pytest`, and SHACL conformance tests. Report exact commands and results; never claim tests ran if they did not.
4. Ensure examples contain no personal, sensitive, confidential, or unlicensed material.
5. Preserve prior-art attribution; cite original standards and papers in documentation. Do not invent DOI or source details.
6. Update README and specifications when behavior changes; record design decisions and compatibility implications.
7. Keep PRs small, reviewable, and reversible. Do not merge your own work without human review.

## Initial acceptance criteria
The first repository-bootstrap PR is complete only when:
- The proposed structure, minimal install instructions, and test command work from a clean checkout.
- CI executes a smoke test without external services or secrets.
- Governance/licensing status is accurately labeled provisional.
- A subsequent scoped issue exists for the minimal profile and SHACL shapes.
- No claimed KCP benefit, standards adoption, institutional endorsement, or production readiness is fabricated.

## Agent response format
At the end of each task, provide:
- **Implemented:** concrete files and behavior.
- **Validated:** commands run and observed results.
- **Not done:** deferred work, unresolved decisions, and known limitations.
- **Review required:** licensing, governance, architecture, or research claims requiring a human decision.

If blocked by missing permissions, licenses, source documents, or incompatible dependencies, stop the affected action, preserve the rest of the task, and raise a specific issue. Do not silently substitute invented content.