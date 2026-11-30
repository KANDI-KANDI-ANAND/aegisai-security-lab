# AegisAI — Security Testing and CI/CD Workflow

## 1. Overview

AegisAI combines manual security assessment, automated regression testing, static application security analysis, dependency auditing, and CI/CD automation.

The workflow is designed to reproduce known laboratory vulnerabilities and validate security controls.

A successful automated test run confirms that the tested behaviors met their assertions. It does not prove that all vulnerable configurations are secure.

---

## 2. Security Assessment Workflow

```mermaid
flowchart TD
    START["Identify Security Scenario"] --> BUILD["Configure Local Lab"]

    BUILD --> ATTACK["Execute Controlled Attack"]

    ATTACK --> OBSERVE["Inspect Actual Behavior"]

    OBSERVE --> CLASSIFY{"Security Impact Confirmed?"}

    CLASSIFY -->|Yes| FINDING["Document Confirmed Finding"]
    CLASSIFY -->|No| LIMITED["Document Attempt and Limitations"]

    FINDING --> DEFENSE["Apply / Enable Defensive Control"]
    LIMITED --> DEFENSE

    DEFENSE --> RETEST["Retest Secure Configuration"]

    RETEST --> TESTS["Create or Run Regression Tests"]

    TESTS --> REPORT["Record Security Evidence"]
```

The workflow emphasizes observations rather than assumptions about how an LLM or application should behave.

---

## 3. Manual API Security Testing

Burp Suite Community Edition was used to examine authenticated HTTP requests and reproduce API security weaknesses.

The manually tested scenarios included:

| Scenario | Vulnerable behavior | Secure behavior |
|---|---|---|
| AI-001 — BOLA | Another employee's expense returned | HTTP 403 |
| AI-006 — Unauthorized Export | Simulated bulk export recorded | HTTP 403 |
| AI-008 — Cross-Agent Spoofing | Restricted HR document returned | Application result `DENIED` |

For AI-008, the secure API returned HTTP 200 with an internal authorization result of `DENIED`.

This distinction is important: HTTP status alone does not always describe the outcome of an application-level security decision.

---

## 4. Automated Security Regression Testing

The project uses Pytest to validate security behavior.

The regression suite contains tests for:

- JWT authentication and authorization.
- Expense ownership enforcement.
- Excessive tool permissions.
- Untrusted tool-output handling.
- RAG document access restrictions.
- Document integrity verification.
- Memory isolation and manipulation resistance.
- Email recipient authorization.
- Unauthorized bulk export.
- MCP tool security.
- Multi-agent delegation security.

### Test Database Isolation

Pytest uses an isolated temporary SQLite database initialized with synthetic records.

This prevents the normal development database from being modified during the verified test runs.

The current design initializes a test database for each test session.

It does not guarantee a fresh database for every individual test.

---

## 5. GitHub Actions CI/CD Architecture

```mermaid
flowchart TD
    DEV["Developer Push / Pull Request"] --> GITHUB["GitHub Repository"]

    GITHUB --> ACTIONS["GitHub Actions"]

    ACTIONS --> RUNNER["Windows Runner"]

    RUNNER --> UV["Install uv and Python"]

    UV --> APP["Application Test Environment"]
    UV --> BANDITENV["Isolated Bandit Environment"]
    UV --> AUDITENV["Isolated pip-audit Environment"]

    APP --> PYTEST["Run Pytest"]
    BANDITENV --> BANDIT["Bandit SAST"]
    AUDITENV --> AUDIT["Dependency Audit"]

    PYTEST --> XML["JUnit XML Report"]
    BANDIT --> JSON1["Bandit JSON Report"]
    AUDIT --> JSON2["pip-audit JSON Report"]

    XML --> ARTIFACT["Security Report Artifact"]
    JSON1 --> ARTIFACT
    JSON2 --> ARTIFACT

    ARTIFACT --> REVIEW["Review CI Results and Findings"]
```

The environments are separated to prevent scanner dependencies from interfering with application dependencies.

---

## 6. CI/CD Security Checks

The GitHub Actions workflow is defined in:

`.github/workflows/security-ci.yml`

It runs on:

- Pushes to `main`.
- Pull requests targeting `main`.
- Manual workflow dispatch.

The workflow performs:

1. Repository checkout.
2. Python environment installation.
3. Application dependency installation.
4. Dependency compatibility checks.
5. Pytest regression testing.
6. Bandit static security scanning.
7. pip-audit dependency vulnerability scanning.
8. Security report artifact upload.

### Verified Pipeline Results

| Metric | Verified result |
|---|---|
| Automated regression tests | 51 passed |
| Failed tests | 0 |
| Bandit findings | 0 |
| pip-audit findings | 0 in the verified scan |
| GitHub Actions status | Successful |

These are results from a specific verified run, not permanent guarantees.

---

## 7. Security Scanning Tools

| Tool | Role in assessment |
|---|---|
| Burp Suite | Manual HTTP and API security testing |
| Snyk Open Source | Known dependency vulnerability detection |
| Snyk Code | Static source-code security analysis |
| Bandit | Python security-pattern analysis |
| Semgrep | Static code analysis and customizable rules |
| pip-audit | Python dependency vulnerability auditing |
| Gitleaks | Secret detection |
| Pytest | Automated security regression testing |
| GitHub Actions | Automated CI/CD execution |

No single scanner provides complete security coverage.

AegisAI combines these tools with custom tests for AI-specific trust boundaries.

---

## 8. Dependency Risk Management

Snyk previously identified a low-severity LangGraph advisory affecting the project's installed version.

The applicability of this advisory to AegisAI remains under investigation.

A separate pip-audit scan did not report the same issue.

The finding remains documented rather than being dismissed because another scanner returned no vulnerabilities.

See `reports/dependency-findings.md`.

---

## 9. Evidence and Reporting

The repository includes:

- An overall security assessment.
- Eight individual security scenario reports.
- Dependency finding documentation.
- Automated test and scanning report artifacts generated through GitHub Actions.

Evidence should be sanitized before publication.

Do not commit:

- Real API keys.
- Active JWT tokens.
- Real employee records.
- Unredacted authentication headers.
- Local database files.
- Virtual environments.

---

## 10. Limitations

The automated security pipeline has several limitations:

- CI tests do not comprehensively exercise live LLM responses.
- Intentional vulnerable-mode tests may pass by successfully reproducing insecure behavior.
- The dependency manifest is not yet a fully locked dependency graph.
- Static scanners do not reliably identify all AI-specific security weaknesses.
- The current CI workflow runs on Windows.
- Manual Burp Suite tests are not automatically reproduced in CI.

The workflow is intended to provide repeatable security validation within the scope of the AegisAI laboratory.