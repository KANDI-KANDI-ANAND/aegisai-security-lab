# AegisAI — Application Architecture

## 1. Overview

AegisAI is a local enterprise-style AI security assessment laboratory built with Python, FastAPI, LangChain, LangGraph, MCP, and SQLite.

The application contains eight security scenarios that demonstrate application security and AI-specific security weaknesses.

It provides intentionally vulnerable and secure configurations to support controlled attack reproduction, defensive testing, and security validation.

## 2. High-Level Architecture

```mermaid
flowchart TD
    U["Employee / Security Tester"] --> API["FastAPI Application"]

    API --> AUTH["JWT Authentication"]

    AUTH --> EXP["Expense API"]
    AUTH --> AGENT["AI Agent Components"]
    AUTH --> RAG["RAG Policy Assistant"]
    AUTH --> MULTI["Multi-Agent System"]

    EXP --> AC["Object-Level Authorization"]
    AC --> DB[("SQLite Database")]

    AGENT --> TOOLS["Agent Tools"]
    TOOLS --> PERM["Tool Permission Controls"]
    PERM --> DB

    RAG --> RET["Role-Aware Retrieval"]
    RET --> DOC["Document Access Controls"]
    DOC --> KB[("Synthetic Knowledge Base")]

    MULTI --> MANAGER["Manager Component"]
    MANAGER --> HR["HR Specialist Component"]
    HR --> VERIFY["Verified Context Authorization"]
    VERIFY --> KB

    API --> EMAIL["Simulated Email Service"]
    EMAIL --> POLICY["Recipient / Export Policy"]
    POLICY --> OUTBOX[("Local Email Outbox")]

    API -. "Separate local MCP integration" .-> MCP["MCP Client / Server"]
    MCP --> MCPAUTH["MCP Tool Authorization"]
    MCPAUTH --> DB
```

**Note:** This is a logical component diagram, not an exact function-level call graph. The MCP integration is tested as a separate local client/server workflow.

## 3. Core Components

### FastAPI Application

**File:** `app/main.py`

FastAPI provides the HTTP interface for authentication, expense operations, AI-related requests, and intentionally vulnerable security testing endpoints.

Swagger UI is available at `/docs` when the local server is running.

### Authentication

**File:** `app/auth.py`

The authentication component uses JWTs to establish an employee's identity.

Protected application operations use authenticated employee information to enforce security decisions.

Authorization must be based on verified identity and permissions, not claims contained in user prompts or LLM-generated content.

### Database

**Files:** `app/database.py`, `app/models.py`, `app/seed.py`

SQLite stores synthetic employee records, expense records, and application data.

SQLAlchemy provides database models and session management.

The application supports a configurable database URL through `AEGISAI_DATABASE_URL`.

The Pytest configuration uses a separate temporary SQLite database.

### Expense Security

**Files:** `app/expenses.py`, `app/services/expense_service.py`

Expense authorization controls determine whether an employee can access a requested expense record.

The secure implementation checks resource ownership or applicable administrative permissions.

The intentionally vulnerable implementation demonstrates Broken Object Level Authorization.

### AI Agents

**Directory:** `app/agents/`

LangChain and LangGraph support agent workflows and tool use.

The security scenarios explore excessive tool permissions, untrusted tool responses, and the consequences of exposing sensitive operations to inappropriate users.

### RAG Security

**Directories:** `app/rag/`, `app/security/`

The RAG components retrieve information from synthetic policy documents.

Security controls include:

- Role-aware retrieval.
- Confidential document access restrictions.
- SHA-256 document integrity checks.
- Restricted handling of untrusted retrieved content.

The confidential HR policy is a synthetic testing document.

### Memory Security

**Files:** `app/services/memory_service.py`, `app/security/memory_context.py`

Agent memory is treated as potentially untrusted context.

Stored memory content must not independently grant authorization privileges.

The laboratory tests attempts to inject false authority claims through saved memory.

### Simulated Email Export

**Files:** `app/services/email_service.py`, `app/labs/vulnerable_export.py`

The application uses a local simulated email outbox.

The vulnerable configuration demonstrates unauthorized bulk-data export.

The secure configuration restricts access to protected records and applies recipient authorization rules.

No real emails are transmitted during the laboratory experiments.

### MCP Integration

**Directory:** `app/mcp_lab/`

The Model Context Protocol integration exposes expense-related tools through a local MCP client/server implementation.

The security laboratory compares deliberately unrestricted tools with secure, permission-restricted tools.

The local identity mechanism is designed for testing and should not be treated as production-grade authentication.

### Multi-Agent Security

**Directory:** `app/multi_agent/`

The multi-agent system includes manager, expense, and HR specialist components.

The AI-008 scenario demonstrates an authorization failure when an unverified role claim generated during delegation is treated as a trusted identity attribute.

The secure implementation preserves verified employee context across the component boundary.

---

## 4. Security Trust Boundaries

```mermaid
flowchart LR
    INPUT["User Request"] --> AUTH["Authenticated Identity"]

    INPUT --> UNTRUSTED["Untrusted Prompt Content"]

    AUTH --> VERIFIED["Verified Request Context"]

    UNTRUSTED --> MANAGER["Manager / LLM"]

    MANAGER --> DELEGATION["Generated Delegation"]

    VERIFIED --> CHECK["Authorization Enforcement"]

    DELEGATION --> CHECK

    CHECK -->|Authorized| RESOURCE["Protected Resource"]
    CHECK -->|Unauthorized| DENIED["Access Denied"]

    style VERIFIED fill:#d8f5df,stroke:#18794e,color:#123b25
    style UNTRUSTED fill:#fff0cc,stroke:#b7791f,color:#523b0b
    style DELEGATION fill:#fff0cc,stroke:#b7791f,color:#523b0b
    style CHECK fill:#dbeafe,stroke:#2563eb,color:#173b75
```

### Trust Boundary Principle

The fundamental security principle demonstrated in AegisAI is:

**Untrusted AI-generated content must not become trusted authorization context.**

For example, an AI manager may correctly identify that a user *claims* to be an HR administrator.

However, that claim cannot replace the employee role established through authenticated application context.

In secure mode, authorization decisions remain dependent on verified permissions.

---

## 5. Vulnerable and Secure Modes

AegisAI uses configuration settings to support controlled security experiments.

| Configuration | Purpose |
|---|---|
| `AEGISAI_LAB_MODE=secure` | Enable secure behavior for supported lab scenarios |
| `AEGISAI_LAB_MODE=vulnerable` | Enable intentionally vulnerable behavior for supported lab scenarios |
| `AEGISAI_MCP_LAB_MODE=secure` | Restrict MCP tool exposure |
| `AEGISAI_INJECTION_MODE=clean` | Select clean injected-content behavior |
| `AEGISAI_TOOL_OUTPUT_POLICY=strict` | Restrict untrusted tool-output fields |
| `AEGISAI_DATABASE_URL` | Select the SQLite database used by the application |

Not all security scenarios necessarily use the same mode-switching mechanism.

Intentionally vulnerable functionality must be used only in the isolated local laboratory.

---

## 6. Security Design Principles

AegisAI demonstrates several important security engineering principles:

1. Enforce authorization at the protected resource boundary.
2. Separate authenticated identity from untrusted AI-generated claims.
3. Restrict agent tools according to least-privilege principles.
4. Treat RAG content, memory, and external tool output as untrusted.
5. Prevent unauthorized bulk-data access and simulated export.
6. Validate access restrictions independently of LLM behavior.
7. Use automated regression tests to verify security controls.
8. Document confirmed vulnerabilities and unsuccessful attack attempts separately.

---

## 7. Architecture Limitations

This project is an educational security laboratory.

Its limitations include:

- Synthetic data rather than production records.
- Local SQLite storage.
- Local LLM inference using Ollama.
- Intentionally vulnerable implementations.
- Laboratory-oriented MCP identity handling.
- Session-level temporary database isolation during testing.
- Limited automated evaluation of probabilistic LLM behavior.

The architecture should not be interpreted as a production deployment reference.