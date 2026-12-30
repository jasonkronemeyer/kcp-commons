# Synthetic conformance examples

Every example is invented for structural testing. `https://example.org/kcp/`
identifiers, toy domain predicates, source references, and rights labels do
not identify real evidence, licenses, people, communities, or policies.
Sources are references only and are not retrieved. The intentionally false
arithmetic example demonstrates that SHACL conformance is not truth.

| Example | Expected | Purpose or expected violation |
| --- | --- | --- |
| [minimal](valid/minimal.trig) | Pass | Unknown/absent evidence; optional links omitted. |
| [supporting](valid/supporting.trig) | Pass | A purported supporting citation. |
| [conflicting](valid/conflicting.trig) | Pass | Supporting citation and disagreement coexist. |
| [retracted](valid/retracted.trig) | Pass | A historical retracted packet. |
| [restricted](valid/restricted.trig) | Pass | A governed source is referenced without disclosure. |
| [false-claim](valid/false-claim.trig) | Pass | False claim with a citation; structure is not truth. |
| [missing-assertion](invalid/missing-assertion.trig) | Fail | Missing assertion graph link. |
| [missing-provenance](invalid/missing-provenance.trig) | Fail | Missing attribution. |
| [missing-context](invalid/missing-context.trig) | Fail | Missing contextual applicability. |
| [missing-rights](invalid/missing-rights.trig) | Fail | Missing rights reference and label. |
| [missing-lifecycle](invalid/missing-lifecycle.trig) | Fail | Missing review/lifecycle description. |
| [wrong-graph](invalid/wrong-graph.trig) | Fail | Attribution is outside the provenance graph. |
