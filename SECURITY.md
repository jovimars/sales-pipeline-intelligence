# Security

CRM exports can contain sensitive commercial information and personal data.

## Rules
- Never commit passwords, API keys, access tokens, certificates, CRM credentials, or production exports.
- Use sanitized or fictional example data.
- Minimize reproduced personal information in reports.
- Apply least privilege to any future external integration.
- Keep secrets outside version control.
- Review integrations and permissions whenever capabilities change.

## Incident handling
If sensitive data is committed accidentally, remove it, rotate affected credentials, review repository history, and document the incident through the organization's security process.

These controls follow the repository security standard's principles of least privilege, defense in depth, secure defaults, transparency, and traceability. 
