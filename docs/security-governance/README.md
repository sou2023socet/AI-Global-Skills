# Security and Governance

This area documents repository-level AI safety and governance boundaries.

- Central policy: `shared/policies/security-governance.json`
- Permission policy: `shared/policies/permission-policy.md`
- Audit report: `PROJECT_SECURITY_AUDIT.md`
- Implementation report: `SECURITY_IMPLEMENTATION_REPORT.md`

The repository's policy is fail-closed in intent but cannot itself enforce host,
tool, network, process, or filesystem boundaries. Runtime enforcement remains a
host/platform responsibility.
