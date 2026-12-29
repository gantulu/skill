# Repository Standards

A skill is a directory containing required `SKILL.md`. Required frontmatter: `name` and `description`. Name uses lowercase letters, digits, and hyphens, maximum 64 characters. Description is non-empty and at most 1024 characters. Keep SKILL.md focused on activation, workflow, safety, and reference links. Use relative links for package-local references. Scripts document prerequisites, inputs, outputs, and failure behavior. Avoid mandatory dependencies unless justified. Platform-specific behavior belongs in adapters or generated packaging metadata, not universal core.
