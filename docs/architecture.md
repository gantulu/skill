# Repository Architecture

This is a hybrid multi-skill monorepo. Each directory under `skills/` is a portable package with its own required `SKILL.md`, resources, version, and changelog. Canonical platform-neutral sources live under `skills/<name>/`. Platform adapters document installation differences; they must not fork core behavior.

- `shared/`: content genuinely reused by multiple skills.
- `scripts/`: repository validation and packaging.
- `docs/`: repository-wide policies.
- `skills/<name>/references/`: domain knowledge owned by one skill.
- `skills/<name>/assets/`: templates and static assets owned by one skill.

A skill must remain usable when copied without this repository. Required runtime resources therefore live inside its package. Use progressive disclosure: metadata for discovery, SKILL.md for core procedure, references loaded only when relevant.
