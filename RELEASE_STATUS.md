# Release status

**Loom-foo 0.101.0. The [complete ZIP](https://github.com/ejct/loom-foo/releases/download/v0.101.0/loom-foo-0.101.0-complete.zip) contains all 56 skills. The original ZIP remains available with 55 skills.**

56 skills in the complete package, five manifest formats, and project artwork. See [GitHub Releases](https://github.com/ejct/loom-foo/releases) for published versioned archives. Marketplace availability is not claimed.

## Compatibility

| Client | Source format | Fresh-context installation and behavior |
|---|---|---|
| ChatGPT | `plugin.json` | Not verified for this package |
| Codex | `.codex-plugin/plugin.json` | Not verified |
| Claude | `.claude-plugin/plugin.json` | Not verified |
| Google Antigravity | `.antigravity-plugin/plugin.json` | Not verified |
| Gemini CLI | `gemini-extension.json` | Not verified |

## Getting started

Clone `https://github.com/ejct/loom-foo.git` or obtain a versioned archive from GitHub Releases. Inspect [the inventory](SKILL_INVENTORY.json). Cloning or downloading does not install the plugin. Use your client's documented installation procedure for the relevant format. With the skill available, `loom-foo` is the natural invocation; concrete user tasks take precedence. ChatGPT may provide explicit `@loom-foo` selection when the plugin is available.

## Release boundaries

Source-available under the [Community License](LICENSE); earlier valid MIT permissions survive. Static source checks and packaging checks do not establish runtime discovery, selection, or efficacy. See [Support](SUPPORT.md) for contact options; dedicated confidential reporting channels are not yet verified.
