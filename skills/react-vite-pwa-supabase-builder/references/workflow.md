# Full-Lifecycle Workflow

1. Triage the task and define a verifiable outcome.
2. Inspect repository state and relevant files.
3. Map requirements to affected components.
4. Research current official documentation when version-sensitive.
5. Design the smallest viable change.
6. Implement using existing conventions.
7. Run focused checks, then broader regression checks according to risk.
8. Diagnose and safely recover from failures.
9. Update affected documentation.
10. Report changes, commands, outcomes, and residual risks.

Do not force every task through every phase. A small UI fix does not need database architecture review; a schema migration needs data and rollback analysis.
