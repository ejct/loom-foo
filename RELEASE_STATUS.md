# Release status

**Loom-foo 0.100.0 — public source release.**

54 skills, five manifest formats, and project artwork. See [GitHub Releases](https://github.com/ejct/loom-foo/releases) for published versioned archives. Marketplace availability is not claimed.

## Compatibility

| Client | Source format | Fresh-context installation and behavior |
|---|---|---|
| ChatGPT | `plugin.json` | Not verified for this release |
| Codex | `.codex-plugin/plugin.json` | Not verified |
| Claude | `.claude-plugin/plugin.json` | Not verified |
| Google Antigravity | `.antigravity-plugin/plugin.json` | Not verified |
| Gemini CLI | `gemini-extension.json` | Not verified |

## Install in ChatGPT

1. Open [ChatGPT on the web](https://chatgpt.com/) and go to **Plugins**. Look for **Add ZIP file**.
2. [Download loom-foo-0.100.0.zip](https://github.com/ejct/loom-foo/releases/download/v0.100.0/loom-foo-0.100.0.zip). Keep it zipped. GitHub’s **Code → Download ZIP** gives you the source tree instead.
3. Select **Add ZIP file**, choose the downloaded file and follow the prompts.
4. Open a new chat, type `@` and select **loom-foo** from the suggestions. Try asking “Review this signup flow and identify the biggest obstacle for a new user.”

**No Add ZIP file?** Check that you’re using the web version and the intended workspace. In a managed workspace, ask an admin about plugin uploads. If the option is unavailable, this import method is unavailable to you. [OpenAI’s import guide](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt)

The imported copy won’t update automatically. We verified the archive and its checksum. Import on a fresh account remains unverified.

## Load the skills in Codex for one project

From the project root on macOS or Linux, run the following in a shell with Git installed. Use a fresh destination to avoid overwriting existing skills.

```sh
test ! -e .agents/skills && test ! -L .agents/skills && mkdir -p .agents &&
git clone --depth 1 --branch v0.100.0 https://github.com/ejct/loom-foo.git .agents/loom-foo &&
ln -s loom-foo/skills .agents/skills
```

If `.agents/skills` already exists, skip the commands above. Extract the [release ZIP](https://github.com/ejct/loom-foo/releases/download/v0.100.0/loom-foo-0.100.0.zip) outside your project and copy only the desired folders from `skills/` into `.agents/skills/`, preserving existing folders. Start Codex in the project and check the skills list for `execution-control`. This loads individual skills without registering the plugin. [Codex skill locations](https://developers.openai.com/codex/skills/)

## Release boundaries

Source-available under the [Community License](LICENSE); earlier valid MIT permissions survive. Static source checks and packaging checks do not establish runtime discovery, selection, or efficacy. See [Support](SUPPORT.md) for contact options; dedicated confidential reporting channels are not yet verified.
