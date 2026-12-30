<!-- Faithful Markdown transcription of the v0.1 working research matrix; classifications remain provisional. -->

# KCP Research Evidence and Requirements Matrix

A critical prior-art map and empirical research guide | Version 0.1 | December 2026

Jason Kronemeyer | Research Fellow, Quello Center, Michigan State University

Status: Proposed research instrument for collaborative review. Mappings are provisional and do not represent completed full-text appraisal or an institutional position.

## Purpose and use

This matrix maps proposed Knowledge Claim Packet (KCP) requirements to established research and standards, distinguishes what is already available from what may require profile-level specification, and defines tests for a fair Baseline B versus KCP comparison. It is designed to guide the selected critical annotated bibliography and subsequent requirements specification, not to presume KCP novelty.

### Classification key

| Code | Meaning | Interpretation |
| --- | --- | --- |
| A | Established | A capability is already supported in relevant models, standards, or systems; no KCP novelty claim. |
| B | Integration/profile choice | Existing components appear capable; KCP may standardize a particular composition or constraint. |
| C | Specification question | A proposed requirement needs a precise schema, semantics, governance decision, or conformance rule. |
| D | Empirical hypothesis | An expected benefit must be measured against a capable baseline; never asserted as proven. |

Codes are not mutually exclusive: a requirement can have an established technical foundation (A), a proposed KCP constraint (B/C), and an unvalidated benefit (D). “Evidence” below means a research lead or documented standard capability, not independent verification of a performance claim.

## 1. Requirement-to-evidence matrix

| ID / requirement | Prior art / source leads | Status | KCP specification question | Proposed test |
| --- | --- | --- | --- | --- |
| R01 Atomic, identifiable claim | Nanopublications; Groth et al. (2010); nanopub guidelines | A; B | Specify KCP claim granularity and mandatory assertion graph constraints. | Round-trip claim identity, RDF compatibility and lossless export. |
| R02 Claim and derivation provenance | PROV-O (2013); Groth et al. (2010); Kuhn et al. (2016) | A; B | Define required agent, activity, source, and derivation links; distinguish origin from evidence support. | Blind reviewer reconstructs source-to-claim lineage; missing-link rate. |
| R03 Content integrity and authentication | Trusty URIs; Kuhn & Dumontier (2014); Kuhn et al. (2026) | A; C | State hash/signature profile and identity trust model; integrity is not truth or authority. | Tamper detection; signature verification; false authority inference. |
| R04 Multi-source support and contradiction | SEPIO; Brush et al. (2016); Menotti et al. (2025) | A/B; C; D | Define evidence relation semantics and provenance of aggregation; avoid claiming multi-source support is new. | Support/conflict retrieval precision and recall on adjudicated corpus. |

| ID / requirement | Prior art / source leads | Status | KCP specification question | Proposed test |
| --- | --- | --- | --- | --- |
| R05 Evidence certainty and methods | GRADE; Guyatt et al. (2008); SEPIO | B; C; D | Preserve domain-specific assessment method, assessor, date and uncertainty; no universal truth score. | Agreement with expert evidence assessment; missing caveats. |
| R06 Observation vs interpretation vs AI inference | Bucur et al. (2023); SEPIO; RAG literature | B; C; D | Define statement-type labels and derivation chain, including model-assisted transformation. | Unsupported-inference detection and correct attribution. |
| R07 Context and applicability | PROV-O; RO-Crate; domain ontologies | B; C; D | Specify applicability scope, population, timeframe, exclusions, and known limitations when relevant. | Out-of-context reuse rate in blinded AI and human tasks. |
| R08 Rights and reuse policies | W3C ODRL (2018); Creative Commons; RO-Crate | A/B; C; D | Separate packet license from underlying evidence rights; policy expression does not enforce compliance. | Permission classification accuracy; prohibited reuse incidents. |

| ID / requirement | Prior art / source leads | Status | KCP specification question | Proposed test |
| --- | --- | --- | --- | --- |
| R09 Community and Indigenous authority | CARE; Carroll et al. (2020); Christen (2015); Local Contexts | B; C; D | Model steward, authority, consent and restrictions with community-defined governance; labels cannot substitute for consent. | Cross-system preservation of authority and consent; community-led review. |
| R10 Revision, supersession and retraction | Nanopublication lifecycle documentation; PROV-O | A/B; C; D | Map existing nanopub versioning first; distinguish source change, claim revision and governance decision. | Retraction propagation and stale-claim reuse rate. |
| R11 Portable research artifact packaging | RO-Crate; Soiland-Reyes et al. (2022); FAIR Digital Objects | A/B; C; D | Decide whether KCP is nanopub profile, RO-Crate payload, or cross-format mapping. | Export/import fidelity across two implementations; metadata loss. |
| R12 Persistent discovery and distributed access | Kuhn et al. (2016, 2018); Giachelle et al. (2021); FDO services | A/B; D | Distinguish packet representation from indexing, resolver, persistence and access services. | Discovery success, retrieval latency and availability. |

| ID / requirement | Prior art / source leads | Status | KCP specification question | Proposed test |
| --- | --- | --- | --- | --- |
| R13 Review status and accountability | Bucur et al. (2023); nanopub publishing patterns | A/B; C; D | Specify reviewer role, review event, decision status and authorization boundaries. | Review decision traceability and reviewer time. |
| R14 AI-grounded reuse | Lewis et al. (2020); Menotti et al. (2025); RAG baselines | B; C; D | Define claim/evidence retrieval contract, attribution and rights checks for AI systems. | Citation support, conflict recognition, context preservation and cost. |
| R15 Conformance and interoperability | RDF; SHACL; nanopubs; RO-Crate; ODRL; PROV-O | B; C; D | Create machine-checkable minimum profile and extension rules; avoid incompatible duplication. | SHACL pass rate, cross-platform validation, false rejection. |
| R16 Operational burden and sustainability | Kuhn et al. (2018); Schwardmann (2020); system evaluation literature | D | Quantify mandatory metadata creation, review, storage and lifecycle maintenance costs. | Authoring time, storage, throughput, maintenance and total cost. |

## 2. Baseline B versus KCP: comparison controls

Same corpus and tasks: Use the same claims, source documents, conflicting evidence, rights scenarios, and governance cases in both conditions.

Capable baseline: Baseline B must include nanopublications plus relevant available extensions, provenance, evidence links, policy representation and lifecycle functions; do not compare with an artificially stripped baseline.

Only profile constraints differ: KCP condition adds explicit mandatory fields, controlled semantics, validation rules and workflow requirements. Document each difference before testing.

Blinded adjudication: Have domain reviewers label claim support, conflicts, contextual limits and permissible reuse without knowing the condition.

Outcome and cost measures: Report precision/recall or error rates where applicable, review time, authoring effort, interoperability, and maintenance overhead. Include confidence intervals and failure analysis.

Governance safeguards: Tribal and community-governed cases require appropriate authority, participation, permissions and data handling; do not treat synthetic labels as consent.

## 3. Annotated bibliography drafting queue

| Priority | Source group | Annotation focus / matrix links |
| --- | --- | --- |
| 1 | Groth 2010; Kuhn & Dumontier 2014; Kuhn 2016, 2018, 2026 | Assertion, integrity, decentralized publication, scale, trust (R01-R03, R12). |
| 1 | Brush 2016 (SEPIO); Menotti 2025; Bucur 2023 | Evidence relations, conflicting sources, formal review (R04-R06, R13-R14). |
| 1 | Soiland-Reyes 2022; De Smedt 2020; Schwardmann 2020 | Packaging, FDO services and cross-system boundaries (R11-R12, R15-R16). |
| 1 | Carroll 2020; Christen 2015; Local Contexts materials | Collective benefit, authority, consent and cultural context (R09). |
| 2 | W3C PROV-O; W3C ODRL; nanopub lifecycle docs | Normative vocabulary, rights and revision semantics (R02, R08, R10, R15). |
| 2 | Guyatt 2008 (GRADE); Lewis 2020 (RAG); Giachelle 2021 | Certainty, AI retrieval baseline and discovery usability (R05, R12, R14). |

For every annotation, capture: objective; method; actual findings; limitations; KCP relevance; matrix IDs; evidence type (peer-reviewed, standard, documentation, preprint); DOI/version; verification status; and what the source does NOT establish.

## 4. Open decisions and verification log

- Architectural boundary: decide whether KCP is a nanopublication application profile with optional RO-Crate/FDO mappings or a broader interchange contract.

- Minimum required metadata: determine which fields are universal versus domain-specific or governance-specific; justify each mandatory field against authoring cost.

- Authority model: identify who can approve, contest, retract, or restrict reuse; community protocols cannot be inferred from licensing metadata alone.

- Menotti et al. (2025): published journal listing and author materials have shown different author lists; retain discrepancy until authoritative version is reconciled.

- Bibliographic verification: finalize complete APA 7 citations and DOI resolution at annotation time; this matrix is a provisional source map, not a completed source-by-source verification audit.

## 5. Source identifiers for the annotation phase

Groth, Gibson, & Velterop (2010), DOI 10.3233/ISU-2010-0613.

Kuhn & Dumontier (2014), DOI 10.1007/978-3-319-07443-6_27.

Kuhn et al. (2016), DOI 10.7717/peerj-cs.78; Kuhn et al. (2018), DOI 10.1109/eScience.2018.00024.

Giachelle et al. (2021), DOI 10.7717/peerj-cs.335; Bucur et al. (2023), DOI 10.7717/peerj-cs.1159.

Menotti et al. (2025), DOI 10.1007/s00799-025-00431-x; Kuhn et al. (2026), DOI 10.1007/978-3-032-42015-2_8.

Brush et al. (2016), SEPIO, CEUR Vol. 1747 (no verified DOI).

Soiland-Reyes et al. (2022), DOI 10.3233/DS-210053; De Smedt et al. (2020), DOI 10.3390/publications8020021; Schwardmann (2020), DOI 10.5334/dsj-2020-015.

Guyatt et al. (2008), DOI 10.1136/bmj.39489.470347.AD; Carroll et al. (2020), DOI 10.5334/dsj-2020-043; Christen (2015), DOI 10.26077/78d5-47cf.

W3C PROV-O (2013), https://www.w3.org/TR/prov-o/; W3C ODRL (2018), https://www.w3.org/TR/odrl-model/.

Lewis et al. (2020), Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks, NeurIPS 33.

Nanopublication Community, guidelines and lifecycle documentation, https://nanopub.net/docs/; Local Contexts (2024), DOI 10.5281/zenodo.13127019.
