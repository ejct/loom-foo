# What's new in Loom-foo

English · [Українська](WHATS_NEW.uk.md) · [Changelog](CHANGELOG.md) · [Installation](README.md#installation)

## v0.101.2

[Download the complete package](https://github.com/ejct/loom-foo/releases/download/v0.101.2/loom-foo-0.101.2.zip) · 57 skills.

- Failure Learning routes confirmed recurring skill failures to Skill Maintenance for dependency checks and rollback planning. A single missed activation does not justify a rewrite.
- Skill Safety checks third-party instructions before reuse in trusted workflows. Reading or comparing a skill alone does not trigger an installation review.

## v0.101.1

[Download the complete package](https://github.com/ejct/loom-foo/releases/download/v0.101.1/loom-foo-0.101.1.zip) · 57 skills.

### Skill Safety: the agent checks suspicious skills

**Skill Safety** tells the agent how to inspect the exact files of an outside skill before installing or updating it, without running those files. If a suspicious skill is already installed, the agent can review it from a session that cannot load the suspect skill. It distinguishes what was installed from what actually ran and what impact the evidence supports.

The package also updates **Execution Control** and **Source Retrieval**: the agent is directed to check skills before installation and flag repository findings that could affect a skill. This is guidance for the agent, not an automatic block in your app. Automatic selection hasn't been verified in a live client.

[Download only Skill Safety](https://github.com/ejct/loom-foo/releases/download/v0.101.0/loom-foo-skill-safety-0.1.0.zip) · [Read the Skill Safety guide](skills/loom-foo-skill-safety/SKILL.md)

The standalone ZIP contains a skill folder, not an importable plugin. Unpack it only for a client that supports installing individual skill folders, or follow the guide without installing. No second copy is needed if Loom-foo already includes the skill.

### Skill Maintenance

- **Optimize a collection of skills:** the agent maps what each skill does, spots proven overlap and gaps, and suggests a change that keeps required capabilities.
- **Adapt an existing skill:** the agent fits it to a new task or environment without discarding what already works.
- **Roll back a change:** the agent checks version history and dependencies, previews what would be undone, and preserves unrelated later edits.

### Other changes

- **The agent can check a specific claim.** Fact Checking traces the claim to its sources and explains what's supported, what's wrong, and what it couldn't establish.
- **The agent should recover missing material before relying on it.** This applies to required instructions and sources; if it can't recover them, it should say what remains unchecked. It can reuse a full, still-available source when the exact version matches.
- **The agent should stick to the requested outcome.** When it chooses a direction through Magic Word, it should explain its choice. When it prepares professional writing, it should review what the intended reader will understand.
- **The agent gives a shorter account of its work.** It still distinguishes instructions read from methods used. If Local Learning is explicitly off, the agent is directed not to open the learning journal.

**Skills:** Fact Checking (added); Execution Control, Intent Understanding, Magic Word, Prose Writing and [other updates and repairs](CHANGELOG.md#additional-updates-in-the-complete-01010-package).

## 0.100.0 — Better task continuity and context-grounded initiative

The Magic Word helps the agent continue authorized work. The agent gets guidance on grounding intent, checking assumptions and retaining permitted lessons across tasks. New reasoning and information-architecture methods support complex decisions. Client discovery, behavior and private persistence depend on actual host support and authority.

## 0.58.0 — The agent explores unfamiliar topics before planning

Research Discovery gives agents a dedicated method to map unfamiliar subjects, identify useful questions and shape a research plan. Try asking your agent to explore an emerging technology for your product.

**Skills:** Research Discovery (added); Research Design, Project Planning. Full details and versions — [changelog](CHANGELOG.md).


## 0.57.0 — Translation, translation review and terminology

Translation, Translation Analysis and Terminology add distinct methods for translating texts, comparing translations and resolving terminology. Updated methods also address continuity, evidence and verification across multiple kinds of work.

**Skills:** Translation, Translation Analysis, Terminology (added); 27 existing skill version changes. Full details and versions — [changelog](CHANGELOG.md).


## 0.47.0 — Words are part of the interface.

UX Writing provides a specialist method for interface labels, messages and recovery copy. This source snapshot also incorporates email evidence methods and updates to design and writing guidance.

**Skills:** UX Writing (added); Email Intake, Design, Design Review, Design Systems, Drafting, Editorial Review, Experience Design, Failure Learning, Information Design, Narrative Design and other cumulative updates. Full details and versions — [changelog](CHANGELOG.md).


## 0.46.0 — Recovery for partly configured projects

Project Integration adds partial-setup diagnosis and bounded repair guidance while preserving existing pins and authority.

**Skills:** Project Integration. Full details and versions — [changelog](CHANGELOG.md).


## 0.45.0 — The agent preserves what works when refining a design

Identity and Graphic Design add guidance for controlled revisions. Onboarding and execution inspection also receive targeted refinements.

**Skills:** Onboarding, Execution Inspector, Identity Design, Graphic Design. Full details and versions — [changelog](CHANGELOG.md).


## 0.44.0 — The agent retrieves evidence from correspondence

Email Intake offers read-only evidence reconstruction from authorized correspondence; Link Intake has a clearer boundary for email sources.

**Skills:** Email Intake (added); Link Intake. Full details and versions — [changelog](CHANGELOG.md).


## 0.43.0 — The agent shows sources and limits of verification

Updated guidance addresses source traceability, saved-output readback and verification boundaries.

**Skills:** Agent Task Design, Change Verification, Skill Engineering. Full details and versions — [changelog](CHANGELOG.md).


For maintenance, version corrections and exact source-snapshot status, see the changelog.
