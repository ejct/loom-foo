# What's new in Loom-foo

Revision 1.3 · 2026-12-24. Highlights from portable source releases and earlier source previews. Actual skill selection and execution depend on the host, available tools and permissions. No measured efficacy is claimed.

Language: English · [Українська](WHATS_NEW.uk.md) · [Changelog](CHANGELOG.md) · [Release status](RELEASE_STATUS.md)


## After the 0.101.0 ZIP: Fact Checking and stronger task follow-through (source only)

- **Check a specific claim.** Fact Checking traces it back to the source, separates what the evidence supports from what remains uncertain, and states the correction without overstating it.
- **Recover evidence before relying on it.** If required instructions or a source arrive incomplete, the agent should retrieve the missing part or say what it couldn't check. It can reuse a source it already read in full when the exact version still matches.
- **Keep the task on course.** The agent should preserve your actual requirements, explain its chosen direction when you delegate it through Magic Word, and check professional writing from the intended reader’s perspective.
- **Keep execution reports shorter.** The report still distinguishes instructions read from methods applied. An explicit Local Learning opt-out is checked before opening the journal.

Skill Safety remains available. **Skills:** Fact Checking (added); Execution Control, Intent Understanding, Magic Word, Prose Writing, and others (updated). [Full change list](CHANGELOG.md). The latest downloadable release is still 0.101.0.

## 0.101.0 — Check an agent skill before it runs

**New: Skill Safety.** Use Pre-install Check to review the exact files of a third-party skill before installing or updating it. If you've already installed a suspicious skill, use Skill Rescue from a clean session. It separates what was installed from what actually ran and what impact can be confirmed.

**Updated: Execution Control and Source Retrieval.** Loom-foo's instructions now direct the agent to check third-party skills before installation and to flag repository findings that could affect a skill. These are agent instructions, not a block enforced by the client. Automatic selection hasn't been verified in a live client.

[Download the standalone Skill Safety ZIP](https://github.com/ejct/loom-foo/releases/download/v0.101.0/loom-foo-skill-safety-0.1.0.zip) if you don't have the full bundle, or [read the guide](skills/loom-foo-skill-safety/SKILL.md) without installing it.

**Already in the repository before this release:** the bilingual [installation guide](README.md#installation), Claude marketplace configuration fix, [method guide](METHOD_STRUCTURE.md), and [source map](METHOD_MAP.md). They are included in the 0.101.0 snapshot, not new skill features.

[Release downloads](https://github.com/ejct/loom-foo/releases/tag/v0.101.0) · [Technical changelog](CHANGELOG.md#01010--skill-safety).

## 0.100.0 — Better task continuity and context-grounded initiative

Invoke the Magic Word for useful authorized progress, use explicit intent grounding and proactive premise checks, and retain permitted lessons across eligible tasks. New reasoning and information-architecture methods support complex decisions. Client discovery, behavior and private persistence depend on actual host support and authority.

## 0.58.0 — Explore before you plan.

Research Discovery gives agents a dedicated method to map unfamiliar subjects, identify useful questions and shape a research plan. Try asking your agent to explore an emerging technology for your product.

**Skills:** Research Discovery (added); Research Design, Project Planning. Full details and versions — [changelog](CHANGELOG.md).


## 0.57.0 — Work across languages with more attention to meaning.

Translation, Translation Analysis and Terminology add distinct methods for translating texts, comparing translations and resolving terminology. Updated methods also address continuity, evidence and verification across multiple kinds of work.

**Skills:** Translation, Translation Analysis, Terminology (added); 27 existing skill version changes. Full details and versions — [changelog](CHANGELOG.md).


## 0.47.0 — Words are part of the interface.

UX Writing provides a specialist method for interface labels, messages and recovery copy. This source snapshot also incorporates email evidence methods and updates to design and writing guidance.

**Skills:** UX Writing (added); Email Intake, Design, Design Review, Design Systems, Drafting, Editorial Review, Experience Design, Failure Learning, Information Design, Narrative Design and other cumulative updates. Full details and versions — [changelog](CHANGELOG.md).


## 0.46.0 — Recover a partially configured project.

Project Integration adds partial-setup diagnosis and bounded repair guidance while preserving existing pins and authority.

**Skills:** Project Integration. Full details and versions — [changelog](CHANGELOG.md).


## 0.45.0 — Refine designs without losing what already works.

Identity and Graphic Design add guidance for controlled revisions. Onboarding and execution inspection also receive targeted refinements.

**Skills:** Onboarding, Execution Inspector, Identity Design, Graphic Design. Full details and versions — [changelog](CHANGELOG.md).


## 0.44.0 — Turn correspondence into useful evidence.

Email Intake offers read-only evidence reconstruction from authorized correspondence; Link Intake has a clearer boundary for email sources.

**Skills:** Email Intake (added); Link Intake. Full details and versions — [changelog](CHANGELOG.md).


## 0.43.0 — Make agent work easier to inspect.

Updated guidance addresses source traceability, saved-output readback and verification boundaries.

**Skills:** Agent Task Design, Change Verification, Skill Engineering. Full details and versions — [changelog](CHANGELOG.md).


For maintenance, version corrections and exact source-snapshot status, see the changelog.
