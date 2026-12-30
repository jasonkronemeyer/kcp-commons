# Phase 1 minimal profile and dataset validation

- **Status:** PROPOSED; maintainer and domain review required
- **Scope:** Experimental profile, examples, and offline conformance tests
- **Related requirements:** KCP-01–KCP-09 in the proposed profile; mapping to
  R01–R16 is blocked by the missing source matrix.

## Context and decision

The [profile](../../specification/kcp-profile-v0.1.md) uses the established
nanopublication graph roles, PROV-O, Dublin Core, RDFS, CiTO, and SHACL rather
than introducing a new domain vocabulary. An assertion graph is identified by
an IRI; provenance is attributed to an agent, and contextual applicability
and evidence status are recorded separately from publication metadata. An
explicit description allows unsupported, conflicting, or retracted claims
without requiring a supporting source.

For the provisional minimum, rights and access/governance information are
references to labeled resources, while review and lifecycle status are
human-readable descriptions. Unknown status is acceptable. These choices do
not make rights enforceable or verify a source. Using generic descriptions
limits automated interpretation and requires human review.

The shapes use SHACL-SPARQL against a dataset because union-only validation
would not establish which named graph holds each triple. Dataset-wide checks
use a fixed `urn:kcp-commons:dataset-validation-target` solely as a SHACL
target node, not as a packet vocabulary term. The supported test configuration
is RDFLib's `Dataset(default_union=True)` with pySHACL and inference disabled.
Graph-aware query behavior is not claimed to be portable to all SHACL engines.
The one-packet-per-dataset limit is a profile choice, not a general
nanopublication requirement.

The synthetic `example.org` terms are fixture identifiers and toy domain
predicates, not a KCP vocabulary or assertions about real people or data.
They convey no approved license, governance policy, or institutional role.

## Consequences and unresolved decisions

- Maintainers must obtain the authoritative Research Evidence and Requirements
  Matrix and bibliography before mapping R01–R16; none is inferred here.
- Review the suitability of CiTO's citation semantics when the citing
  resource is an assertion graph, and whether SEPIO or another established
  evidence model would better represent support, contradiction, and
  qualification.
- Decide whether structured, independently attributable review and lifecycle
  events, controlled status vocabularies, and explicit unknown-status
  resources should replace or supplement the broad description fields.
- Decide how to identify a specific claim within a potentially multi-triple
  assertion and whether atomicity can be tested; the current shapes cannot.
- Review rights and access representations with legal and community
  governance expertise. Neither labels nor policy metadata prove consent or
  enforce a policy; sensitive evidence must remain in governed repositories.
- Assess SHACL engine interoperability, graph-aware validation, richer
  nanopublication conformance, and RDF serialization round trips beyond the
  tested TriG cases before claiming interoperability.
- The founding charter, ownership, licensing, contributor terms, governance,
  and institutional participation remain unresolved and unchanged.

No signing, integrity verification, evaluation gains, or production readiness
are claimed. Further work needs human review before adoption.
