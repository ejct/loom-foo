# loom-foo · v0.101.1

**[Download Loom-foo v0.101.1](https://github.com/ejct/loom-foo/releases/download/v0.101.1/loom-foo-0.101.1.zip)** · 57 skills. Includes Skill Safety, Fact Checking and Skill Maintenance. [What’s new](WHATS_NEW.md).

**Kung fu for your agents.**

English · [Українська](README.uk.md)

Loom-foo connects 57 skills for AI agents. Describe a task and your agent can choose and combine methods from research, analysis, design, writing, planning, and engineering.

> I spend two hours a week preparing a report. Is it worth spending 20 hours to automate it?

If you still need half an hour to check each report, you’ll recover those 20 hours in week 14. Your agent can compare automation with a simpler template and help you find out which sections people actually use.

[Install Loom-foo](#installation) · [How Loom-foo is organized](METHOD_STRUCTURE.md) · [Source map](METHOD_MAP.md) · [Skill Safety](#skill-safety)

## The Magic Word

> loom-foo

That's it.

Sometimes you know exactly what you want. Sometimes you're curious to see where things can go.

Invoke Loom-foo on its own to let your agent explore the context, discover opportunities, and pursue a worthwhile direction.

**One word. Meaningful progress.**

## A little less hand-holding

### You don't have to know how.

You don't need to be a researcher to commission research, an architect to evaluate a system, or a designer to explore a design problem.

Loom-foo provides professional methods your agent can select, combine, and adapt to the task at hand.

### Curiosity is useful.

An unexpected connection. An overlooked possibility. A better question.

Sometimes the most valuable contribution is something you hadn't thought to ask for. Loom-foo encourages agents to recognize these opportunities and develop them into something useful.

### Think twice. Act once.

Check assumptions before building on them. Examine the evidence before drawing conclusions. Review the result before calling it done.

Loom-foo incorporates critical thinking, verification, and self-correction into the way your agent works.

### Experience should count.

A useful discovery or a mistake worth learning from shouldn't disappear when the conversation ends.

Local Learning allows your agent to retain and reuse methodological experience across tasks and projects, within your privacy settings and available storage.

### A receipt for the work.

What methods were used? What was examined? What was actually done? What remains uncertain?

The Answer Receipt provides a concise account of the agent's work, making its results easier to inspect and evaluate.

## What's inside

A growing network of methods spanning six areas of competence.

| Area | Capabilities |
| --- | --- |
| **Design** | Product and interaction design, information architecture, visual identity, typography, design systems |
| **Research** | Exploration, evidence acquisition and assessment, conceptual modeling, analytical and quantitative reasoning, systems thinking |
| **Planning** | Intent understanding, problem framing, decision analysis, proposals, project planning |
| **Engineering** | Architecture, specifications, agent workflows, execution control, review and verification |
| **Writing** | Narrative, prose, editorial review, UX writing, translation and terminology |
| **Knowledge** | Source retrieval, knowledge extraction, context recovery and knowledge maintenance |

Skills work independently or complement one another. You don't need to memorize their names or assemble workflows yourself.

[Explore the skills](skills/) · [Skill inventory](SKILL_INVENTORY.json)

## How to use

Once Loom-foo is available in your AI client, simply work as you normally would.

- **Have a task?** Describe it in your own words.
- **Want to explicitly involve Loom-foo?** Select the plugin or use the invocation mechanism supported by your client.
- **Want to delegate the next move?** Use the Magic Word on its own.

In ChatGPT, the explicit plugin invocation is `@loom-foo` where the plugin is available. Ordinary spelling variants such as `loom foo` and `loomfoo` are also recognized by the Magic Word guidance when the host makes the skill available.

Native invocation and automatic skill discovery vary across AI clients.

## Skill Safety

The agent reviews a third-party skill without running its files.

- **Pre-install Check.** When asked to install or update a third-party skill, the agent is directed to review the exact files first. If it cannot review essential files or the installer cannot use the reviewed copy, the agent should stop before installing.
- **Skill Rescue.** If a suspicious skill is already installed, the agent can check what was installed, look for evidence that it was loaded or run, and suggest what to do next. Installation alone is not evidence of execution.

[Open the Skill Safety guide](skills/loom-foo-skill-safety/SKILL.md) in a clean session that won't load the suspect skill. You don't need to install the full Loom-foo bundle.

If your Loom-foo bundle already includes Skill Safety, do not install a second copy.

## Your agent. Your environment.

Loom-foo is built around the open [Agent Skills format](https://agentskills.io/), with distribution formats designed for:

- ChatGPT
- Codex
- Claude
- Google Antigravity
- Gemini CLI

The skills themselves require no publisher-operated server, paid API, background daemon, or external orchestration service.

Local Learning uses permitted private storage where available and can be disabled. No automatic transmission of learning records to Loom-foo is required.

Your agent's capabilities, access, and permissions remain governed by your AI environment.

## Getting started

[Compatibility and release status](RELEASE_STATUS.md)

You can also explore the source directly in this repository.

## Installation

For ChatGPT, Claude, Claude Code or Codex, download [the complete v0.101.1 ZIP](https://github.com/ejct/loom-foo/releases/download/v0.101.1/loom-foo-0.101.1.zip).

**Already using Loom-foo?** Do not extract this archive over the previous copy. Keep the old copy intact and try the new package in a separate project or clean profile. ChatGPT copies imported from ZIP do not update automatically. Migration of an installed copy has not been verified for each client.

[SHA256SUMS.txt](https://github.com/ejct/loom-foo/releases/download/v0.101.1/SHA256SUMS.txt) lists the digest for `loom-foo-0.101.1.zip`. On macOS run `shasum -a 256 loom-foo-0.101.1.zip`; on Linux run `sha256sum loom-foo-0.101.1.zip`. Compare the result with the row for that filename. If they differ, do not install the file.

[Look for Skill Maintenance after installing](skills/loom-foo-skill-maintenance/SKILL.md) if your client shows individual skills. The plugin name or version alone does not verify the contents; finding the skill does not establish automatic selection or performance.

[ChatGPT](#chatgpt) · [Claude](#claude) · [Claude Code](#claude-code) · [Codex](#codex) · [Google Antigravity](#google-antigravity) · [Gemini CLI](#gemini-cli)

Choose one method per client. We checked the archive and skill extraction. Client behavior remains unverified.

### ChatGPT


1. Open [ChatGPT on the web](https://chatgpt.com/) and go to **Plugins**. Look for **Add ZIP file**.
2. Choose `loom-foo-0.101.1.zip`. Keep it zipped. GitHub’s **Code → Download ZIP** gives you the source tree instead.
3. Select **Add ZIP file**, choose the downloaded file and follow the prompts.
4. Open a new chat, type `@` and select **loom-foo** from the suggestions. If you can select the plugin, it’s available in this chat.

**No Add ZIP file?** Check that you’re using the web version and the intended workspace. In a managed workspace, ask an admin about plugin uploads. If the option is unavailable, this import method is unavailable to you. [OpenAI’s import guide](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt)

The imported copy won’t update automatically. We verified the archive and its checksum. Import on a fresh account remains unverified.
### Claude

Open **Plugins** in [Customize](https://claude.ai/customize). If custom plugin upload is available, upload `loom-foo-0.101.1.zip` without extracting it. Check for **loom-foo** among installed plugins. If upload is unavailable, Claude Code users can install skills locally. [Claude Help](https://support.claude.com/en/articles/13837440-use-plugins-in-claude)

### Claude Code

Save `loom-foo-0.101.1.zip` in `Downloads`. On macOS or Linux, run this from the root of a project without an older Loom-foo installation. Existing files are skipped.

```sh
unzip -n "$HOME/Downloads/loom-foo-0.101.1.zip" 'skills/*' -d .claude
```

Start Claude Code in the project and type `/loom-foo-skill-maintenance`. Check the suggestions for that command. This installs [project skills](https://code.claude.com/docs/en/skills).

### Codex


Save `loom-foo-0.101.1.zip` in your `Downloads` folder. On macOS or Linux, run this command from your project root. It skips existing files, so use a project without an older Loom-foo installation.

```sh
unzip -n "$HOME/Downloads/loom-foo-0.101.1.zip" 'skills/*' -d .agents
```

Start Codex in the project and look for `loom-foo-skill-maintenance` in the skills list. This adds skills without registering a plugin.
### Google Antigravity

Extract the verified ZIP into a new dedicated directory. With the [Antigravity CLI](https://antigravity.google/docs/plugins/), use the directory that directly contains `.antigravity-plugin/` and `skills/`:

```sh
agy plugin install "/path/to/extracted-loom-foo"
agy plugin list
```

### Gemini CLI

Extract the verified ZIP into a new dedicated directory. With the [Gemini CLI](https://geminicli.com/docs/extensions/), use the directory that directly contains `gemini-extension.json` and `skills/`:

```sh
gemini extensions install "/path/to/extracted-loom-foo"
gemini extensions list
```

Review the trust prompt for that directory only. Do not trust Downloads, a parent directory, or a shared directory for this purpose. The recorded trust can survive a failed install. Do not remove a working copy to try this: the local command is for a fresh installation, not migration. A Git URL can select a different source snapshot from the ZIP.


## Under the hood

Each skill contains focused methodological guidance and supporting material that can be loaded when needed.

Loom-foo combines selective skill activation, professional methods, fundamental reasoning, contextual initiative, and closed-loop execution.

Actual activation and execution depend on the AI client and model. Skills provide guidance, not guarantees of correctness.

## Explore

[Skills](skills/) · [Changelog](CHANGELOG.md) · [What's new](WHATS_NEW.md) · [Contributing](CONTRIBUTING.md) · [Support](SUPPORT.md)

[Privacy](PRIVACY.md) · [Security](SECURITY.md)

---

[Loom-foo Community License 1.0](LICENSE) — source-available. Free for personal, professional and internal business use, including paid work and ordinary outputs. Commercial redistribution and embedding into customer-facing product capabilities require separate permission under the license. Earlier MIT grants remain valid. For commercial inquiries use [Support](SUPPORT.md).

Maintainer: [ejct](https://github.com/ejct).
