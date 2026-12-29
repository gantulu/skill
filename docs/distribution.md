# Distribution Guide

The complete directory under `skills/<name>/` is the canonical package. Copy the entire directory, not only SKILL.md when it references other files.

Runtime conventions change; verify official platform documentation before publishing:
- Claude Code: commonly `.claude/skills/<name>/`.
- Codex: repository skills commonly use `.agents/skills/<name>/`.
- Gemini CLI: supports `.agents/skills/` and `.gemini/skills/`.
- ChatGPT: standalone skills are available in supported desktop/Codex/IDE experiences; broader web/mobile distribution uses plugin packaging. A generic skill folder is not a ChatGPT plugin.

Packaging must preserve core behavior, include resources, and be validated. Runtime testing and plugin publication are separate release activities.
