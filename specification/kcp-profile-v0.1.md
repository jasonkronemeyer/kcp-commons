# KCP Profile v0.1

**Status: PROPOSED, experimental, and not an adopted standard.** KCP Commons
is a research project, not a production platform or a truth certification
system. It is not an official Quello Center or Michigan State University
project. This document proposes an application profile over existing
vocabularies; it does not define a foundational knowledge representation
standard. All requirements below require human review.

## Scope and input

The unit of validation is **one RDF dataset containing exactly one
nanopublication**. The nanopublication has a named head graph, an assertion
graph, a provenance graph, and a publication-info graph, following the
[nanopublication model](http://nanopub.org/wordpress/). Each graph has a
distinct IRI. The packet IRI identifies the nanopublication; the assertion
graph IRI identifies its assertion. In v0.1 an assertion is one or more
triples, including at least one with an IRI subject. The profile does not
establish that these triples express one atomic scientific proposition.

Input examples use RDF 1.1 TriG; [the shapes](../schemas/kcp-shapes.ttl)
validate a dataset with named graphs, not a flattened union graph. The
reference tests use an RDFLib `Dataset(default_union=True)`, pySHACL with
inference disabled, and SHACL-SPARQL `GRAPH` patterns. The union is used for
target discovery; the graph patterns check the required placements. Other
SHACL processors and dataset configurations have not been tested for
equivalence. Input must parse successfully before SHACL runs.

## Proposed minimum

All constraints in this section are proposed. "Required" means required by
this profile, not by nanopublications generally. A status of "unknown" is
permitted; do not infer openness or consent from absent knowledge. Multiple
values are permitted unless explicitly restricted below.

| ID | Level | Location and proposed requirement |
| --- | --- | --- |
| KCP-01 | Required | Exactly one `np:Nanopublication` IRI per dataset. Its type and exactly one each of `np:hasAssertion`, `np:hasProvenance`, and `np:hasPublicationInfo` occur together in a distinct named head graph. Those properties identify distinct graph IRIs. |
| KCP-02 | Required | The assertion graph contains at least one triple with an IRI subject. Its graph IRI is the assertion identifier. No particular domain predicate or claim vocabulary is mandated. |
| KCP-03 | Required | In the provenance graph, the assertion graph IRI has `prov:wasAttributedTo` with an agent IRI. This is a declared attribution, not proof of identity or responsibility. |
| KCP-04 | Required | In the provenance graph, the assertion graph IRI has a nonempty literal `dcterms:coverage` describing contextual applicability and a nonempty literal `dcterms:description` describing evidence status, including when evidence is unknown or absent. |
| KCP-05 | Optional | In the provenance graph, the assertion graph IRI may use `cito:citesAsEvidence` to cite a purported supporting source and `cito:disagreesWith` to cite a source with which the assertion disagrees. Both can coexist; neither is required. These are citation relationships, not evidence-quality assessments. |
| KCP-06 | Conditional | Each KCP-05 relationship **in the provenance graph**, when present, has an IRI object. A source may be inaccessible or governed externally; its content need not be included or retrieved. |
| KCP-07 | Required | In the publication-info graph, the nanopublication IRI has `dcterms:rights` and `dcterms:accessRights` resource IRIs, each with a nonempty `rdfs:label` in that graph describing the stated rights and access/governance status. These may say status is undetermined. |
| KCP-08 | Required | In the publication-info graph, the nanopublication IRI has a nonempty literal `dcterms:description` describing its review and lifecycle status, including when unknown. Retraction does not invalidate an otherwise conforming historical packet. |
| KCP-09 | Optional | Additional provenance, evidence, uncertainty, review events, lifecycle links, rights, policy expressions, and domain context may be represented with appropriate established vocabularies. No extra predicates are required. |

`dcterms:description` and `dcterms:coverage` have broad meanings. Their
interpretation as evidence status, contextual applicability, or review and
lifecycle status follows from the subject and graph placement specified
above; generic Dublin Core consumers will not necessarily infer that
interpretation. The shapes only check that nonempty literals exist: they
cannot determine whether text actually describes the intended status, whether
its content is adequate, or whether multiple descriptions conflict. Rights
and access labels similarly express a claim, not verified legal authority.
The relationship between packet rights and the rights of underlying evidence
must be assessed separately.

`cito:disagreesWith` expresses disagreement by the citing entity with a cited
work; it is not a general-purpose evidence polarity ontology. The provisional
use of an assertion graph as the citing entity and the choice of CiTO over
more specific evidence models require interoperability review. Evidence links
using these predicates outside the provenance graph are not validated as
profile evidence relationships.

## Conformance and limitations

The shapes check only the constraints identified in the table: shape results
do not establish truth, scientific validity, source quality, reliable
attribution, authenticity, completeness, consent, or legal authority.
They do not dereference IRIs or require underlying evidence to be public.
A conforming packet can express a false assertion or a retracted one.
Metadata and policy expression do not enforce rights or community governance.

The profile does not validate all nanopublication conventions, RDF entailment,
controlled vocabularies, source availability, atomicity, evidence polarity,
or the lifecycle of the cited evidence. No signing, hashing, or canonicalization
is defined. Additional graphs and properties are not forbidden; assertions
about their correctness are outside this profile. In particular, processors
must not strip, merge, or move graphs when interpreting a packet. The shapes
can detect that required graph content is missing or moved out of its expected
graph, but cannot distinguish an arbitrary IRI-subject triple from a
meaningful claim. Additional metadata in an assertion graph can therefore
meet the minimum triple-presence check even if the intended assertion is
absent. The checks do not prove the correctness of every cross-graph link or
forbid additional copies of metadata outside its required graph.

Run all conformance cases offline after installing development dependencies:

```sh
python -m pip install -e ".[dev]"
python -m pytest
```

See the [example inventory](../examples/README.md) for individual expected
results and [architecture decision 0002](../docs/decisions/0002-profile-v0.1.md)
for constraints and open decisions.

## Research requirement traceability

The [working research matrix v0.1](../research/evidence-matrix/KCP_Research_Evidence_and_Requirements_Matrix_v0.1.md)
provides R01–R16 and the classifications below. They are provisional research
leads, not a completed appraisal of the referenced sources. Codes can coexist:
**A** established capability; **B** integration/profile choice;
**C** unresolved specification question; **D** empirical hypothesis.
The table maps matrix topics to the *actual* scope of KCP-01–KCP-09, not to
claimed research outcomes. “None” means no corresponding profile requirement,
not that the capability is absent from the underlying standards.

### Phase 1 implementation status

- **Implemented and exercised:** the shapes check the structural portions of
  KCP-01–KCP-08, except that KCP-05's optional citation relations are not
  required and their meaning is not checked. The
  [conformance tests](../tests/test_profile_conformance.py) exercise valid
  and invalid datasets and a TriG graph-preserving round trip.
- **Partially implemented:** the matrix requirements marked **Partial** below
  have only the explicitly described structural or metadata coverage; their
  remaining work is deferred in the same row. No complete R01–R16 requirement
  is claimed solely on the strength of the shapes.
- **Deferred:** rows marked **Deferred** have no implemented requirement-level
  functionality; KCP-09 permits additional metadata but does not validate
  extensions. The table is the repository's tracking record for all deferred
  portions of R01–R16, not a schedule or an approval to implement them.
- **Empirical hypotheses:** any expected benefit, including each matrix **D**
  classification, remains untested against a capable baseline.

| Matrix ID | Matrix classification | Phase 1 status | Proposed profile mapping and remaining work |
| --- | --- | --- | --- |
| R01 | A, B | Partial | KCP-01, KCP-02: graph identity and a nonempty assertion are checked; atomicity is not. A TriG round trip is tested, not general lossless export. |
| R02 | A, B | Partial | KCP-03, KCP-09: attribution is required and additional provenance is optional. Activity, source, derivation and full lineage are not required or validated. |
| R03 | A, C | Deferred | None: integrity and authentication are not specified or implemented. |
| R04 | A, B, C, D | Partial | KCP-04–KCP-06: evidence status and optional citation relations are represented; evidence polarity, aggregation provenance, accuracy and retrieval performance are not established. |
| R05 | B, C, D | Deferred | KCP-09 permits additional assessment information; method, assessor, date and uncertainty are not required or validated. |
| R06 | B, C, D | Deferred | KCP-09 permits extensions; statement types and model-assisted derivation chains are not specified or validated. |
| R07 | B, C, D | Partial | KCP-04 requires a context literal, but population, timeframe, exclusions and limitations are not individually structured or validated. |
| R08 | A, B, C, D | Partial | KCP-07 requires labeled rights and access references. Packet and source rights are not formally separated, and permissions or policy compliance are not validated. |
| R09 | B, C, D | Partial | KCP-07 permits an access/governance description only; authority, steward, consent and community-defined restrictions are not established or validated. |
| R10 | A, B, C, D | Partial | KCP-08 records a text lifecycle description and permits retraction; revision semantics, authorization and propagation are not implemented. |
| R11 | A, B, C, D | Partial | KCP-01–KCP-02 use named graphs and test a TriG round trip; RO-Crate/FDO mappings and cross-implementation packaging are not specified. |
| R12 | A, B, D | Deferred | None: discovery, resolvers, persistent access and availability are outside this profile. |
| R13 | A, B, C, D | Partial | KCP-08 requires a text review status; reviewer roles, review events and authorization are not specified or validated. |
| R14 | B, C, D | Deferred | None: AI retrieval contracts, grounded reuse and rights checks are outside this profile. |
| R15 | B, C, D | Partial | KCP-01–KCP-09 propose structural rules and tests for one documented pySHACL configuration; cross-engine interoperability and false-rejection rates are unmeasured. |
| R16 | D | Deferred | None: authoring, review, storage and maintenance costs have not been measured. |

Rights, governance, review and lifecycle requirements are **provisional**:
labels and descriptions cannot establish consent, legal permission, governing
authority, valid review, or enforcement. Any benefit described by a D
classification remains a hypothesis to be tested against a capable baseline.
The [separate annotated bibliography](../research/bibliography/README.md)
and founding charter remain unavailable.

## Standards and prior art

- [RDF 1.1 Concepts and Abstract Syntax](https://www.w3.org/TR/rdf11-concepts/)
  and [TriG](https://www.w3.org/TR/trig/): RDF datasets and named graphs.
- [Nanopublication model](http://nanopub.org/wordpress/): assertion,
  provenance, and publication-info graph conventions.
- [PROV-O](https://www.w3.org/TR/prov-o/): attribution.
- [Dublin Core Metadata Terms](https://www.dublincore.org/specifications/dublin-core/dcmi-terms/):
  coverage, descriptions, rights, and access-rights metadata.
- [CiTO](http://purl.org/spar/cito/): citation relationship vocabulary.
- [RDF Schema](https://www.w3.org/TR/rdf-schema/): human-readable labels.
- [SHACL](https://www.w3.org/TR/shacl/): structural constraints.

These references are prior art and vocabulary sources, not evidence that KCP
is endorsed by their maintainers or interoperates with every implementation.
