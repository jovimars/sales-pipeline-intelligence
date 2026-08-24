# Release Process

1. Update the skill and affected supporting assets.
2. Run `python scripts/validate.py`.
3. Update `VERSION`, `metadata.json`, and `CHANGELOG.md`.
4. Review examples and templates for consistency.
5. Run CI.
6. Create a release tag matching the version, such as `v1.1.0`.

Use Semantic Versioning:
- MAJOR for breaking behavior
- MINOR for new backward-compatible capability
- PATCH for fixes and documentation improvements
