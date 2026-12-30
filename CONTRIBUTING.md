# Contributing to KCP Commons

KCP Commons is a proposed research project, not an adopted standard or a
production platform. We welcome review of its research framing, prior art,
standards choices, and evaluation approach.

## Status of contribution terms

This document is **provisional**. Project ownership, copyright ownership,
license selection, contributor terms, and governance have not been approved.
Submitting a change does not establish a license grant or imply that it has
been accepted. Do not contribute material unless you have the right to share it
for review under these unresolved conditions.

Do not submit secrets, personal or confidential data, Tribal or
community-governed knowledge, or copyrighted full-text research papers as
fixtures. Public examples must be synthetic or appropriately licensed and
documented. Sensitive evidence belongs in its governed repository; do not
upload it here.

## Proposing a change

1. Open a focused issue or pull request describing the research or engineering
   question, its scope, and any unresolved assumptions.
2. Keep changes small and reviewable. For normative or research claims, cite
   verified prior work and describe compatibility implications.
3. Include focused tests for new behavior and negative cases where applicable.
   Do not claim validation or measured benefits that have not been performed.
4. Run the smoke and profile conformance tests locally:

   ```sh
   python -m pip install -e ".[dev]"
   python -m pytest
   ```

5. Report exact commands and results in the pull request.

Changes remain proposals until reviewed by maintainers under an approved
governance and licensing process.
