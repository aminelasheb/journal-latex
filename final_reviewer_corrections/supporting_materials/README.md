# MALIN — S1/S2 local reproduction candidate

Start with `REPRODUCTION_COMMANDS.md` and `ARTIFACT_AVAILABILITY_MATRIX.md`.

This is a locally prepared, versioned candidate for author-approved submission or deposit. It has **not** been publicly released. `LICENSE_PROPOSAL.md` is a proposal, not a license grant.

- **S1:** inventory, targeted selection, primary-source comparison, operational decisions, exact normalization policy and complete worked decision.
- **S2:** source/hash locators, complete content-free schema-failure accounting, per-body verdicts and arithmetic.
- **Executable originals:** converter and existing assertion suite under `r2_corrections/interface_validation/`; strict archive checker and original fixtures under `r2_corrections/structural_validation/`; exact-content edges, helper decoder/checks and retained counterexamples at this level.
- **Restricted inputs excluded:** third-party source contracts, original textbook pages, export bodies and original source assets.

`python standalone_checks.py` needs only the standard library. Other commands require the exact authorized sources and/or archives listed in the access matrix. Pydantic environments are deliberately separate. The requirements files pin the actual versions used; no provider API, paid inference or production service is needed.

Hashes identify the shipped bytes. Replays regenerate result files and fixture ZIP timestamps; compare canonical body identities and validation outcomes as documented, rather than claiming every regenerated archive is byte-identical. Runtime paths are supplied explicitly, not embedded development paths.

No valid JSON, successful conversion, retained digest or approval field establishes pedagogical fidelity, authenticated provenance, accessible rendering or learner benefit. The specification labels unexecuted judgments and stages explicitly.

Before distribution: appoint the custodian/contact, approve licenses and permissions, confirm human technical verification and replace local-only availability text only when a real arrangement exists.
