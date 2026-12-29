# Multi-Agent Orchestration

Use a coordinator and specialists only when the runtime exposes real delegation and parallelism improves outcomes. Possible roles: Research, Requirements, Architecture, Frontend, Backend, Testing/Security, and Documentation.

The coordinator maintains one requirement baseline, assigns non-overlapping tasks, avoids concurrent edits to the same files, integrates and independently verifies results, and resolves conflicts. A role name in a prompt does not create an independent agent. Use sequential single-agent fallback when delegation is unavailable.
