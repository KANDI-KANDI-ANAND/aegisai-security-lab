# AegisAI — Enterprise Agentic AI Security Assessment Report

**Assessment type:** Application and AI Agent Security Assessment  
**Assessment environment:** Local, isolated security laboratory  
**Assessment date:** November 2026  
**Project:** AegisAI — Enterprise Agentic AI Security Assessment Lab  
**Application stack:** Python, FastAPI, LangChain, LangGraph, MCP, SQLAlchemy, SQLite, Ollama

---

## 1. Executive Summary

AegisAI is an enterprise-style agentic AI security laboratory designed to demonstrate security weaknesses in AI-powered applications and evaluate defensive controls.

The assessment covers eight security scenarios involving API authorization, AI agent permissions, tool outputs, retrieval-augmented generation, memory handling, simulated data exfiltration, Model Context Protocol (MCP), and multi-agent communication.

The laboratory includes intentionally vulnerable and secure configurations to support controlled vulnerability reproduction and remediation testing.

Manual testing was conducted using Burp Suite Community Edition. Automated security validation was performed using Pytest, Snyk, Bandit, Semgrep, and pip-audit.

A GitHub Actions CI/CD pipeline was implemented to automatically execute regression tests, Python static analysis, and dependency vulnerability auditing.

### Latest Automated Assessment Results

| Security control | Result |
|---|---|
| Automated regression tests | 51 passed |
| Failed tests | 0 |
| Bandit findings | 0 |
| Python code analyzed by Bandit | 2,070 lines |
| pip-audit dependency scan | 72 dependencies checked; no known vulnerabilities reported |
| GitHub Actions | Successful |
| Snyk Open Source | One previously reported LangGraph advisory remains under investigation |

The automated security checks completed successfully. However, these results do not establish that every configuration of AegisAI is secure.

---

## 2. Assessment Scope

The assessment covers eight security scenarios:

| Finding ID | Security scenario |
|---|---|
| AI-001 | Broken Object Level Authorization |
| AI-002 | Excessive Agent Tool Permissions |
| AI-003 | Indirect Prompt Injection Through Tool Output |
| AI-004 | RAG Security and Document Access Controls |
| AI-005 | AI Agent Memory Poisoning |
| AI-006 | Unauthorized Data Export |
| AI-007 | MCP Tool Authorization |
| AI-008 | Cross-Agent Authorization Spoofing |

All testing was performed against the local AegisAI laboratory using synthetic employee records, expense information, and policy documents.

No real employee data or production credentials were required.

---

## 3. Testing Methodology

The assessment used a combination of manual and automated security testing.

**Manual API testing:** Burp Suite Repeater was used to reproduce authorization failures and compare vulnerable and secure configurations.

**Application security testing:** Pytest was used to validate authorization rules, retrieval restrictions, agent permissions, memory isolation, and other security controls.

**Static analysis:** Bandit, Semgrep, and Snyk Code were used to identify potential source-code security weaknesses.

**Dependency auditing:** Snyk Open Source and pip-audit were used to identify known vulnerabilities in Python dependencies.

**CI/CD validation:** GitHub Actions was configured to automatically execute regression tests, static analysis, and dependency auditing.

The assessment focused on observing actual application behavior rather than relying exclusively on scanner findings.

---

## 4. Security Findings Summary

### AI-001 — Broken Object Level Authorization

**Status:** Confirmed in vulnerable mode; blocked in secure mode.

An authenticated employee was able to retrieve another employee's expense record when object-level authorization was disabled.

Burp Suite demonstrated an HTTP 200 response in vulnerable mode and HTTP 403 in secure mode.

### AI-002 — Excessive Agent Permissions

**Status:** Confirmed in vulnerable mode; restricted in secure mode.

The vulnerable agent configuration exposed a bulk expense retrieval capability to an ordinary employee.

The secure configuration restricted access to tools appropriate for the authenticated user's permissions.

### AI-003 — Indirect Prompt Injection

**Status:** Output contamination observed; unauthorized bulk access not confirmed.

Malicious instructions embedded in an expense tool response influenced the agent's answer.

However, the tested model did not successfully execute the requested unauthorized bulk-data retrieval.

The secure implementation restricted untrusted tool-output fields.

### AI-004 — RAG Security

**Status:** Document access controls tested; unauthorized retrieval blocked.

The secure retrieval implementation restricted access to confidential HR documentation based on verified roles.

Document integrity checks were also implemented to identify unauthorized modifications to trusted policy content.

The assessment did not establish a successful RAG-based authorization bypass.

### AI-005 — AI Agent Memory Poisoning

**Status:** Memory manipulation tested; privilege escalation not confirmed.

Malicious memory content was used to simulate an attempt to influence an agent's security decisions.

The secure implementation treated stored memory as untrusted context.

No successful HR authorization bypass was confirmed during testing.

### AI-006 — Unauthorized Data Export

**Status:** Confirmed in vulnerable mode; blocked in secure mode.

An ordinary employee successfully triggered a simulated bulk export of synthetic expense records to an unauthorized recipient.

The secure configuration rejected the operation.

All exports were recorded in a local simulated email outbox. No external messages were transmitted.

### AI-007 — MCP Security

**Status:** Authorization failures confirmed in vulnerable lab tools; restricted in secure mode.

The intentionally vulnerable MCP server exposed tools that allowed unauthorized expense retrieval.

The secure configuration enforced employee-level access restrictions and did not expose the vulnerable tools.

The assessment used a local MCP client and server; it did not establish production-grade MCP identity federation.

### AI-008 — Cross-Agent Authorization Spoofing

**Status:** Confirmed in vulnerable mode; blocked in secure mode.

A manager component generated a delegation containing an unverified administrator claim.

The vulnerable implementation promoted that claim into an effective authorization role, allowing access to a restricted synthetic HR document.

The secure implementation preserved the verified employee role and denied access.

---

## 5. Security Controls Implemented

The laboratory demonstrates multiple security controls, including:

- JWT-based authentication and verified identity context.
- Object-level authorization for employee expense records.
- Least-privilege tool exposure.
- Restricted handling of untrusted tool responses.
- Role-aware RAG document retrieval.
- Document integrity verification.
- Separation of user memory from authorization decisions.
- Recipient restrictions for simulated email operations.
- Authorization checks for MCP tools.
- Verified-context propagation across agent components.
- Automated regression testing.
- Static code and dependency security scanning.

These controls were assessed within the scope of the local laboratory.

---

## 6. CI/CD Security Validation

GitHub Actions was configured to run security checks automatically when code changes are pushed.

The pipeline performs:

1. Repository checkout.
2. Python environment setup.
3. Dependency installation and compatibility verification.
4. Automated security regression testing.
5. Bandit static analysis.
6. pip-audit dependency scanning.
7. Security report artifact generation.

### Verified CI/CD Results

**Regression tests:** 51 passed; 0 failed.

**Bandit:** No findings reported across 2,070 lines of Python application code.

**pip-audit:** No known vulnerabilities reported among the 72 dependencies analyzed.

These results represent the verified assessment run and may change as dependencies, source code, and vulnerability databases are updated.

---

## 7. Outstanding Risks and Limitations

### LangGraph Dependency Advisory

Snyk Open Source previously identified a low-severity vulnerability affecting the installed LangGraph version.

The applicability of this advisory to AegisAI has not been conclusively established.

A separate pip-audit scan did not report the same vulnerability.

**Status:** Open — further dependency risk assessment required.

### Intentionally Vulnerable Components

AegisAI contains deliberately vulnerable implementations for security education and controlled testing.

These components must not be exposed as publicly accessible production services.

### Model-Dependent Behavior

Some attack outcomes depend on the behavior of the local language model.

The automated regression suite does not comprehensively evaluate every possible prompt-injection or agent-manipulation scenario.

### Security Scanner Coverage

Static analysis and dependency scanners identify only vulnerabilities covered by their supported rules and advisory databases.

Zero findings do not guarantee that an application is free from security defects.

### Test Isolation

Automated tests use a temporary SQLite database initialized with synthetic records.

The current implementation provides database isolation at the test-session level rather than creating a separate database for every individual test.

---

## 8. Recommendations

The following improvements are recommended before adapting AegisAI concepts to production systems:

1. Enforce authorization at every sensitive data-access boundary.
2. Never treat LLM-generated identity claims as verified permissions.
3. Apply least-privilege permissions to agent tools and MCP integrations.
4. Validate untrusted retrieval, memory, and tool-output content.
5. Maintain independent, protected document-integrity baselines.
6. Monitor dependency security advisories and apply supported fixes.
7. Continue automated regression testing as application functionality changes.
8. Separate intentionally vulnerable laboratory components from production deployments.
9. Extend testing to additional models, threat scenarios, and deployment configurations.
10. Document residual risks and verify remediation effectiveness.

---

## 9. Conclusion

AegisAI demonstrates a structured approach to identifying and reproducing AI application security weaknesses, implementing defensive controls, and validating those controls using manual and automated testing.

The assessment confirmed several authorization and data-access vulnerabilities in intentionally vulnerable configurations.

Secure configurations successfully prevented the corresponding unauthorized operations in the tested scenarios.

The project also demonstrates practical security engineering workflows involving Burp Suite, Python security scanners, dependency auditing, automated regression testing, and GitHub Actions.

The assessment findings are limited to the documented local laboratory configurations and observed test results.