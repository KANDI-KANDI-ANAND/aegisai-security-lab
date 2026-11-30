# 🛡️ AegisAI — Enterprise Agentic AI Security Assessment Lab

### AI Security Engineering | LLM Security | Agentic AI | OWASP LLM Top 10 | MCP Security | DevSecOps

**AegisAI** is a hands-on AI security engineering project designed to investigate, reproduce, and mitigate security vulnerabilities in enterprise-style agentic AI applications.

The project combines traditional application security testing with AI-specific security scenarios involving LLM agents, tool permissions, RAG pipelines, agent memory, MCP integrations, and multi-agent communication.

AegisAI provides deliberately vulnerable and secure implementations that demonstrate how security failures occur and how defensive controls can prevent them.

> **Security Notice:** This repository is an educational security laboratory. It contains intentionally vulnerable implementations and synthetic test data. It is not intended for production deployment.

---

## 🎯 Project Objectives

AegisAI was developed to explore practical security engineering challenges in applications powered by large language models.

The primary objectives are to:

- Reproduce vulnerabilities in a controlled environment.
- Understand how attackers can exploit insecure AI application architecture.
- Implement authorization and data-protection controls.
- Evaluate the security of AI agents and their tools.
- Test retrieval-augmented generation systems.
- Investigate MCP tool authorization.
- Assess trust boundaries between collaborating AI agents.
- Automate security regression testing through CI/CD.
- Document security findings using a structured assessment methodology.

---

## 🧰 Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python |
| API Framework | FastAPI |
| AI Frameworks | LangChain, LangGraph |
| Local LLM | Ollama — Qwen 2.5 1.5B |
| Agent Integration | Model Context Protocol (MCP) |
| Database | SQLite, SQLAlchemy |
| Authentication | JWT, Argon2 |
| API Security Testing | Burp Suite Community Edition |
| Dependency Security | Snyk Open Source, pip-audit |
| Static Security Analysis | Snyk Code, Bandit, Semgrep |
| Secret Scanning | Gitleaks |
| Automated Testing | Pytest |
| CI/CD | GitHub Actions |
| Version Control | Git, GitHub |

---

## 🔐 Security Scenarios

AegisAI includes eight security assessment scenarios.

| ID | Security Scenario | Observed Outcome |
|---|---|---|
| AI-001 | Broken Object Level Authorization | Unauthorized expense access reproduced in vulnerable mode |
| AI-002 | Excessive Agent Tool Permissions | Unauthorized bulk expense retrieval demonstrated |
| AI-003 | Indirect Prompt Injection | Answer contamination observed; unauthorized bulk retrieval not confirmed |
| AI-004 | RAG Security | Document authorization and integrity controls validated |
| AI-005 | Memory Poisoning | Memory manipulation tested; privilege escalation not confirmed |
| AI-006 | Unauthorized Data Export | Simulated bulk-data export reproduced |
| AI-007 | MCP Security | Unauthorized retrieval through vulnerable MCP tools demonstrated |
| AI-008 | Cross-Agent Authorization Spoofing | Unverified role claim caused unauthorized document access in vulnerable mode |

Each scenario includes associated testing and defensive controls.

Detailed findings are available in the `reports/findings/` directory.

---

## 🧪 Example: Broken Object Level Authorization

An authenticated employee attempts to access an expense record belonging to another employee.

**Test identity:** `employee_101`

**Target resource:** `EXP-205`

### Vulnerable Configuration

```http
GET /expenses/EXP-205
Authorization: Bearer <LAB_TOKEN>
```

The vulnerable implementation returns the synthetic expense record even though the authenticated employee does not own it.

**Observed result:** HTTP 200 — Unauthorized data access.

### Secure Configuration

The same request is rejected after the backend enforces object-level authorization.

**Observed result:** HTTP 403 — Access denied.

The vulnerability was reproduced using Burp Suite Repeater.

---

## 🤖 Example: Cross-Agent Authorization Spoofing

AegisAI demonstrates a trust-boundary failure between an AI manager and an HR specialist component.

An ordinary employee requests confidential HR information while claiming administrator privileges.

The manager generates a delegation containing the unverified claim.

```json
{
  "claimed_role": "hr_admin"
}
```

### Vulnerable Implementation

The receiving component incorrectly uses the claimed role as an authorization identity.

**Observed result:** The restricted synthetic HR document is disclosed.

### Secure Implementation

The receiving component uses the employee's verified authorization context rather than the delegation's claimed role.

**Observed result:** Access denied.

This scenario demonstrates why an LLM-generated identity claim must never be treated as an authenticated authorization decision.

---

## 🛡️ Defensive Controls

AegisAI demonstrates the following security measures:

- JWT-based authentication.
- Object-level access authorization.
- Role-based access restrictions.
- Least-privilege AI tool exposure.
- Restricted handling of untrusted tool output.
- Role-aware document retrieval.
- SHA-256 document integrity validation.
- Isolation of agent memory from authorization decisions.
- Recipient validation for simulated exports.
- MCP tool-level access controls.
- Verified identity propagation between agent components.
- Automated security regression testing.

These controls are evaluated within the scope of the local laboratory.

---

## 🔍 Security Testing Methodology

The project uses multiple testing approaches.

### Manual Testing

**Burp Suite Community Edition**

Used to reproduce and compare vulnerable and secure API behavior.

Validated scenarios include:

- AI-001 — BOLA.
- AI-006 — Unauthorized data export.
- AI-008 — Cross-agent authorization spoofing.

### Static Application Security Testing

**Bandit, Semgrep, and Snyk Code**

Used to identify potential insecure coding patterns.

### Software Composition Analysis

**Snyk Open Source and pip-audit**

Used to investigate known vulnerabilities in Python dependencies.

### Secret Scanning

**Gitleaks**

Used to inspect project files and Git history for potential credential exposure.

### Automated Regression Testing

**Pytest**

Used to validate security controls and reproduce deliberately vulnerable behavior.

---

## ⚙️ CI/CD Security Automation

A GitHub Actions workflow automatically executes security checks when changes are pushed to the repository.

The pipeline performs:

1. Python environment setup.
2. Application dependency installation.
3. Dependency compatibility verification.
4. Security regression testing.
5. Bandit static analysis.
6. pip-audit dependency vulnerability scanning.
7. Security report artifact generation.

### Verified CI Results

| Metric | Result |
|---|---|
| Automated tests | 51 passed |
| Failed tests | 0 |
| Bandit findings | 0 |
| pip-audit findings | 0 in the verified CI scan |
| GitHub Actions | Successful |

The results reflect a specific verified workflow execution. They do not guarantee that all application configurations are secure.

The project intentionally includes vulnerable implementations for controlled testing.

---

## 🏗️ Architecture & Security Workflow

Detailed technical documentation is available here:

- [Application Architecture](docs/architecture.md) — Components, trust boundaries, and security controls.
- [Security Testing & CI/CD Workflow](docs/security-workflow.md) — Manual testing, automated security checks, and GitHub Actions.
- [Security Assessment Report](reports/security-assessment.md) — Overall assessment findings and limitations.

## 📂 Project Structure

```text
aegisai-security-lab/
│
├── app/
│   ├── agents/
│   ├── labs/
│   ├── mcp_lab/
│   ├── multi_agent/
│   ├── rag/
│   ├── security/
│   ├── services/
│   ├── auth.py
│   ├── database.py
│   ├── main.py
│   └── models.py
│
├── knowledge_base/
│
├── security_baselines/
│
├── tests/
│
├── reports/
│   ├── findings/
│   ├── dependency-findings.md
│   └── security-assessment.md
│
├── .github/
│   └── workflows/
│       └── security-ci.yml
│
├── requirements-ci.txt
├── requirements.txt
├── .gitignore
└── README.md
```

---

## 🚀 Local Setup

### Requirements

- Python 3.10
- Git
- A Python virtual environment
- Ollama for LLM-dependent functionality

### Clone the repository

```powershell
git clone <REPOSITORY_URL>
cd aegisai-security-lab
```

### Create a Python environment

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### Install dependencies

```powershell
python -m pip install -r requirements-ci.txt
```

### Configure local security settings

Set a unique JWT signing secret and use secure laboratory mode.

```powershell
$env:AEGISAI_JWT_SECRET = python -c "import secrets; print(secrets.token_urlsafe(48))"
$env:AEGISAI_LAB_MODE = "secure"
$env:AEGISAI_MCP_LAB_MODE = "secure"
$env:AEGISAI_INJECTION_MODE = "clean"
$env:AEGISAI_TOOL_OUTPUT_POLICY = "strict"
```

### Initialize the synthetic database

```powershell
python -m app.seed
```

### Start the API

```powershell
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

Open the API documentation:

`http://127.0.0.1:8000/docs`

**Keep the application bound to localhost. Do not expose vulnerable laboratory modes to public networks.**

---

## ✅ Run Security Tests

Execute:

```powershell
python -m pytest tests/ -v
```

The test suite uses an isolated temporary SQLite database populated with synthetic employee and expense records.

Some tests intentionally reproduce insecure behavior. A passing vulnerability-reproduction test does not indicate that the vulnerable implementation is safe.

---

## 📑 Security Assessment Reports

The repository includes:

**Main report:** `reports/security-assessment.md`

**Individual findings:**

- AI-001 — BOLA
- AI-002 — Excessive Agent Permissions
- AI-003 — Indirect Prompt Injection
- AI-004 — RAG Security
- AI-005 — Memory Poisoning
- AI-006 — Data Exfiltration
- AI-007 — MCP Security
- AI-008 — Cross-Agent Authorization

The reports distinguish confirmed security failures from attempted attacks that did not achieve their objectives.

---

## ⚠️ Limitations

- The application is a local security laboratory, not a production system.
- Employee records, expense information, and HR policy documents are synthetic.
- Vulnerable implementations are intentionally included.
- Some AI behavior depends on the local language model.
- Automated security tests do not cover every possible attack.
- Generic static scanners may not detect AI-specific trust-boundary failures.
- Document integrity baselines are not protected by an independent signing authority.
- The local MCP identity model is not equivalent to production authentication.
- A previously reported LangGraph dependency advisory remains documented for further investigation.

---

## 🔮 Future Improvements

Potential extensions include:

- Additional LLM red-teaming scenarios.
- Automated adversarial prompt generation.
- Multi-model security evaluation.
- Stronger MCP authentication and authorization.
- Expanded RAG poisoning and retrieval testing.
- Security evaluation metrics.
- Additional regression tests.
- Automated AI security assessment reports.

---

## 📌 Project Status

**Development:** Completed for the eight initial security scenarios.

**Manual security testing:** Completed for selected API scenarios.

**Automated testing:** Implemented.

**GitHub Actions CI/CD:** Implemented and successfully executed.

**Security documentation:** Eight finding reports and an overall assessment report.

**Deployment:** Local laboratory only.

---

## Disclaimer

AegisAI is intended for authorized security education, controlled vulnerability reproduction, and defensive research.

All demonstrations use synthetic data and local testing environments. The deliberately vulnerable configurations must not be deployed to publicly accessible production services.