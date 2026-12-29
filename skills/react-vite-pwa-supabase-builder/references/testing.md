# Risk-Based Testing

Select checks based on changed code, user impact, and failure likelihood.

- Static: formatting, lint, type-check, metadata validation.
- Unit: deterministic business logic.
- Integration: UI/backend/storage/API boundaries.
- End-to-end: critical user journeys where tooling exists.
- Regression: fixed defects and adjacent high-risk flows.
- Security: secret exposure, authorization boundaries, and input handling.

For skill behavior evaluations, use prompt scenarios with expected trigger behavior and observable acceptance criteria. Include positive triggers, negative controls, existing-repository tasks, ambiguity, recovery, and safety boundaries. Capture traces/artifacts where runtime tooling permits. Static validation is not proof of model behavior. Start with 10–20 scenarios and expand as regressions are found. Run on each target runtime before claiming compatibility.
