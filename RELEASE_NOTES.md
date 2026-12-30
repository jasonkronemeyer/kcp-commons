# Release notes

## Unreleased: proposed Phase 1

**Experimental research proposal; not an adopted standard or production
release.** [KCP Profile v0.1](specification/kcp-profile-v0.1.md) proposes
nanopublication-based graph structure and associated metadata, with SHACL
checks and synthetic conformance tests for the documented RDFLib/pySHACL
dataset configuration. No production validator or packet-processing CLI is
included.

Structural conformance **does not establish scientific validity, evidence
quality, governance authorization, consent, or empirical benefits**. A
conforming packet may contain a false or retracted assertion. Policy metadata
does not enforce rights, and referenced evidence need not be public.

The [requirements table](specification/kcp-profile-v0.1.md#research-requirement-traceability)
distinguishes implemented structural checks, partially implemented and
deferred R01–R16 requirements, and untested empirical hypotheses. The
[dependency review](docs/decisions/0002-profile-v0.1.md#dependency-deprecation-review)
records RDFLib deprecation warnings, affected parsing/serialization and
SPARQL evaluation, and recommended follow-up.

Licensing, copyright ownership, contributor terms, governance, and other
architecture decisions remain provisional and require maintainer review.
These notes do not announce or authorize a public release.
