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

## Proposed licensing and copyright approach

The [draft charter](CHARTER.md) recommends MPL-2.0 for software, subject to
ownership and compatibility review, and proposes CC BY 4.0 for original
documentation and specifications where the necessary rights are available.
Neither license has been adopted for this repository.

The proposed approach is for contributors or other applicable rights holders
to retain copyright and grant rights through the applicable project license,
without assigning copyright to the project. Contributors should identify
third-party material and confirm they have authority to share it; ownership
or permission may instead belong to an employer or another rights holder.

This is not an operative grant or agreement. Submitting a contribution does
not, by itself, establish the proposed grant or retroactively license existing
work. The project still needs to review rights and compatibility, obtain any
necessary permissions, and decide how grants will be recorded before adopting
these terms.

## Proposed stewardship

The draft charter proposes Jason Kronemeyer as initial steward, maintainers
who review and support contributions, and a pathway toward shared
governance. Appointments, decision rules, and the transition remain subject
to approval; see the [governance proposal](GOVERNANCE.md).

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
