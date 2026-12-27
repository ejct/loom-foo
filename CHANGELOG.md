# Changelog

## 0.101.2

- Failure Learning routes confirmed recurring skill failures to Skill Maintenance for dependency checks and rollback planning. A single missed activation does not justify a rewrite.
- Skill Safety checks third-party instructions before reuse in trusted workflows. Reading or comparing a skill alone does not trigger an installation review.

## 0.101.1

- Adds Skill Maintenance: portfolio optimization, adaptation of an existing skill, and dependency-aware rollback.
- Packages the earlier complete 0.101.0 improvements, including Fact Checking and the Local Learning opt-out instructions.
- Clarifies how to check the downloaded file, recognize the new skill, and keep an existing installation intact while testing a fresh copy.
- Keeps the standalone Skill Safety download and the historical 0.101.0 release unchanged.

## Additional updates in the complete 0.101.0 package

- Add Fact Checking for bounded verification of factual claims, distinct from source retrieval and evidence assessment.
- Improve exact-source recovery, intent fidelity and reference reuse; consolidate shared receipt instructions and check Local Learning opt-out before opening the journal.
- Add an explanation of the direction chosen through Magic Word and a recipient-perspective review for professional writing.
- Integrate integrity fixes across existing skills while preserving the two Skill Safety workflows from 0.101.0. Earlier L1/L2 relocation is not included.
- These changes are included in the complete package, but not in the original published ZIP. Runtime selection and operation are unverified.

### Added

- `loom-foo-fact-checking` 0.1.0

### Updated (old → new)

- `loom-foo-advocacy` 0.2.0 → 0.2.1
- `loom-foo-agent-task-design` 0.31.0 → 0.31.1
- `loom-foo-analytical-reasoning` 0.4.0 → 0.4.1
- `loom-foo-architecture-design` 0.11.0 → 0.11.1
- `loom-foo-architecture-review` 0.7.0 → 0.7.1
- `loom-foo-change-review` 0.8.0 → 0.8.1
- `loom-foo-change-verification` 0.10.0 → 0.10.1
- `loom-foo-conceptual-modeling` 0.4.0 → 0.4.1
- `loom-foo-configurator` 0.10.1 → 0.11.1
- `loom-foo-cross-context-transfer` 0.11.0 → 0.11.1
- `loom-foo-decision-analysis` 0.7.0 → 0.7.1
- `loom-foo-editorial-review` 0.9.0 → 0.9.1
- `loom-foo-email-intake` 0.10.0 → 0.11.1
- `loom-foo-evidence-acquisition` 0.10.0 → 0.10.1
- `loom-foo-evidence-assessment` 0.10.0 → 0.10.1
- `loom-foo-execution-audit` 0.6.0 → 0.6.1
- `loom-foo-execution-control` 0.14.0 → 0.15.1
- `loom-foo-exploratory-research` 0.4.0 → 0.4.1
- `loom-foo-information-architecture` 0.5.0 → 0.5.1
- `loom-foo-integrated-design` 0.13.2 → 0.13.3
- `loom-foo-intent-understanding` 0.2.0 → 0.3.1
- `loom-foo-knowledge-extraction` 0.11.0 → 0.11.1
- `loom-foo-knowledge-retrieval` 0.16.0 → 0.16.1
- `loom-foo-magic-word` 0.12.0 → 0.13.1
- `loom-foo-problem-understanding` 0.8.0 → 0.8.1
- `loom-foo-project-integration` 0.5.0 → 0.6.1
- `loom-foo-project-knowledge-maintenance` 0.9.0 → 0.9.1
- `loom-foo-proposal-development` 0.12.0 → 0.12.1
- `loom-foo-prose-writing` 0.12.0 → 0.13.1
- `loom-foo-quantitative-reasoning` 0.5.0 → 0.5.1
- `loom-foo-research-design` 0.14.0 → 0.14.1
- `loom-foo-sanity-check` 0.10.2 → 0.10.3
- `loom-foo-source-retrieval` 0.14.0 → 0.14.1
- `loom-foo-specification-design` 0.10.0 → 0.10.1
- `loom-foo-systems-thinking` 0.3.0 → 0.3.1
- `loom-foo-terminology` 0.3.0 → 0.3.1
- `loom-foo-translation` 0.4.0 → 0.4.1
- `loom-foo-translation-analysis` 0.4.0 → 0.4.1
- `loom-foo-work-decomposition` 0.6.0 → 0.7.1

Same-version file changes: `loom-foo-creative-reasoning`, `loom-foo-design-review`, `loom-foo-design-systems`, `loom-foo-experience-design`, `loom-foo-failure-learning`, `loom-foo-graphic-design`, `loom-foo-handoff`, `loom-foo-identity-design`, `loom-foo-independent-derivation`, `loom-foo-information-design`, `loom-foo-narrative-design`, `loom-foo-project-planning`, `loom-foo-symbol-design`, `loom-foo-typography`, `loom-foo-ux-writing`.

No removals, renames or restorations.

## 0.101.0 — Skill Safety

- **Pre-install Check:** review the exact content of a third-party skill before installing or updating it through Loom-foo. Hold when the package cannot be reviewed or the installer cannot use the reviewed files.
- **Skill Rescue:** triage an already-installed suspicious skill without running it again. The same skill can also be used independently; do not install a second copy alongside the bundle.
- Source Retrieval and Execution Control now hand off skill-related risks before installation. Native client routing has not been verified.

## 0.100.0 — public release

This release supersedes the 0.58.0 public source preview and contains 54 skills.

- **BREAKING (0.x):** skill identities and composition contracts have evolved. Consult the current inventory before migrating a pinned invocation or workflow. Do not assume previous IDs remain supported.
- Magic Word: natural invocations, context-grounded initiative, intent grounding, and concrete-task precedence.
- Execution Control: proactive premise checks, review, recovery and closed-loop execution guidance.
- Local Learning: default guidance for minimized, authorized experience reuse across eligible projects; session-only fallback; opt-out; no enabled shared learning service.
- Expanded reasoning, decision, research, design, writing and knowledge capabilities; inspect [the inventory](SKILL_INVENTORY.json) for exact individual versions.
- Public-only privacy and authority corrections, operational accessibility checks, bilingual README, consistent manifest presentation and project artwork.
- Licensing: Loom-foo now uses the Loom-foo Community License 1.0 for the whole release. Personal, professional and internal business use remain free; commercial redistribution and customer-facing product embedding require separate permission. Earlier MIT grants remain effective. See [LICENSE](LICENSE).

Individual public-only corrections advance affected skill patch versions; the bundle and individual skills are independently versioned. Structural verification is not proof of automatic routing or runtime behavior.

## Earlier source history

The previous public source snapshot and its [historical changelog](https://github.com/ejct/loom-foo/blob/d115b57ca3c296be5a42337b1b087c57b2753282/CHANGELOG.md) remain unchanged, including their applicable MIT grants. Earlier source previews are not represented as tagged distributions.
