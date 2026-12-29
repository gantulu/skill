# Gantulu Skill Repository

A multi-skill repository built around the Agent Skills open standard.

- `skills/`: independently versioned, self-contained skills.
- `shared/`: reusable repository-wide standards.
- `scripts/`: validation utilities.
- `docs/`: governance and distribution guidance.
- `.github/workflows/`: continuous validation.

## Available skills

| Skill | Purpose | Version |
|---|---|---:|
| [react-vite-pwa-supabase-builder](skills/react-vite-pwa-supabase-builder/) | React + Vite + TypeScript engineering with adaptive backend and PWA guidance | 1.0.0 |

Validate with Python 3.10+: `python scripts/validate_all.py`.
See [CONTRIBUTING.md](CONTRIBUTING.md) and [docs/distribution.md](docs/distribution.md).
