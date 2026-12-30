# Phase 0 foundation

- **Status:** Provisional; maintainer review required
- **Scope:** Repository bootstrap only

## Context

The repository previously contained its research-framing README and agent
instructions, but no founding charter, evidence matrix, bibliography, package,
tests, or governance and licensing documents. The README describes KCP as a
research concept and its technical stack as proposed, not finalized.

## Provisional choices

- Provide a minimal `src/`-layout Python package named `kcp-commons`, importable
  as `kcp`, requiring Python 3.11 or newer.
- Test Python 3.11, 3.12, and 3.13 in CI. The smoke test is the only project
  behavior currently implemented.
- Use setuptools for packaging and pytest as a development-only dependency.
  RDFLib, pySHACL, and other proposed domain dependencies are deferred until
  there is a scoped profile or implementation requirement.
- Add starter contribution, governance, conduct, security, and citation
  metadata, all clearly marked provisional where approval is unresolved.
- Do not add a `LICENSE` file or make a final copyright or licensing choice.

## Not decided

Maintainers must review project ownership and copyright, software and
documentation licenses, contributor permissions, governance and conduct
processes, security response ownership, author attribution, and the missing
founding and research source materials. This bootstrap does not imply
institutional endorsement, an operational research process, or readiness for
production use.
