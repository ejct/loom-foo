# Changelog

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
