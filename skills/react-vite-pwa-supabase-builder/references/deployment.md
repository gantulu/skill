# Deployment Guardrails

Identify target platform, environments, build command, runtime configuration, and secret handling. Development and staging actions may proceed only within granted access and scope. Production deployment, irreversible database changes, destructive data operations, and changes with significant external impact require explicit authorization. Prepare rollback steps for risky releases. Verify health after authorized deployment and report commit, environment, checks, and unverified behavior.
