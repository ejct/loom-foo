# What's new in Loom-foo

Revision 1.3 · 2026-12-24. Highlights from portable source releases and earlier source previews. Actual skill selection and execution depend on the host, available tools and permissions. No measured efficacy is claimed.

Language: English · [Українська](WHATS_NEW.uk.md) · [Changelog](CHANGELOG.md) · [Release status](RELEASE_STATUS.md)


## 0.101.0 — Skill Safety and clearer setup

- **Review skills before installing or updating them.** When you ask Loom-foo to install a third-party skill, it should review the exact files first and pause if it cannot verify that those are the files the installer will use. Repository reviews now flag risks that could affect a skill, including risks in its dependencies or build and release files. This is guidance for the agent, not a host-level block.
- **Check a suspicious skill you've already installed.** Skill Rescue separates what was installed, what actually ran, and what impact you can confirm. [Skill Safety is also available as a standalone ZIP](https://github.com/ejct/loom-foo/releases/download/v0.101.0/loom-foo-skill-safety-0.1.0.zip). If you already have the full 0.101.0 bundle, don't install a second copy. [Read about both workflows](README.md#skill-safety).
- **Find the right installation steps.** The English and Ukrainian guides cover ChatGPT, Claude, Claude Code, Codex, Google Antigravity, and Gemini CLI. The Claude plugin marketplace configuration was also corrected. [Installation guide](README.md#installation).
- **See how the 55 skills fit together.** The new [method guide](METHOD_STRUCTURE.md) explains the roles skills play; the [source map](METHOD_MAP.md) shows where they refer to one another.

[Release downloads](https://github.com/ejct/loom-foo/releases/tag/v0.101.0) · [Technical changelog](CHANGELOG.md#01010--skill-safety). The release checks do not establish installation or automatic skill selection in each client.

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
