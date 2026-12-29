# Contributing

Preserve the Agent Skills directory format. Keep each skill independently usable and independently versioned. Keep core instructions concise; move detailed material into references. Prefer official, version-matched documentation. Never claim tests, compatibility, or deployment passed without evidence. Update evaluation cases when behavior changes. Keep scripts dependency-light and safe by default.

## Change workflow

Inspect repository state and user changes; update the affected skill, references, changelog, and tests together; run `python scripts/validate_all.py`; perform runtime evaluations when available. Document exact commands, results, and limitations. Never commit credentials, private data, or generated secrets.
