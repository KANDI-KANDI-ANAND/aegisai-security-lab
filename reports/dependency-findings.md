# AegisAI — Dependency Security Findings

## DEP-001: LangGraph Cache-Key Collision

- Scanner: Snyk Open Source
- Package: langgraph
- Installed version: 1.2.22
- Vulnerability: CVE-2026-14742
- Snyk ID: SNYK-PYTHON-LANGGRAPH-17817813
- Reported severity: Low
- Dependency paths: 2
- Patched release: Not available at scan time

### Description

Snyk reports that LangGraph's cache-key generation
may produce collisions for different inputs.

### Potential impact

Incorrect cache reuse may occur in applications
that use the affected caching functionality.

### AegisAI impact

Not yet determined.

### Remediation

Investigate whether AegisAI uses the affected
caching functionality.

Avoid using untrusted data as authorization context.

Monitor for a patched release.

### Status

Open — Investigation required.