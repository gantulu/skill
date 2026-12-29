# Basic Security Baseline

Never commit secrets or expose privileged keys in client bundles. Use environment variables appropriately and keep server-only secrets on trusted servers. Validate untrusted input at trust boundaries. Apply authorization on backend/server, not only in UI. Avoid logging tokens, passwords, personal data, or secret environment values. Inspect relevant dependency advisories when risk warrants. Preserve security controls and escalate critical vulnerabilities.
