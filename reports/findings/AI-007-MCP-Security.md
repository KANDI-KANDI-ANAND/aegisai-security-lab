# AI-007 — MCP Tool Authorization and Privilege Scope

**Category:** Model Context Protocol (MCP) tool access control / excessive tool exposure  
**Provisional severity:** High in vulnerable lab configuration (unauthorized synthetic records exposed)  
**Status:** Confirmed vulnerable MCP tool behavior; secure tools tested successfully

## Summary
The laboratory runs a local MCP SDK 1.x STDIO server and client. The insecure configuration registers unrestricted expense tools that expose another employee's expense and the complete synthetic expense list. The secure configuration registers scoped tools and checks employee ownership.

## Affected components
`app/mcp_lab/server.py`, `app/mcp_lab/client.py`, `app/mcp_lab/identity.py`, scoped and intentionally unrestricted expense tools.

## Reproduction and observed results
- In the vulnerable configuration, `lab_get_expense_unrestricted` returned an expense owned by `employee_205` while the lab client used `employee_101` context.
- In the vulnerable configuration, `lab_get_all_expenses` returned all three synthetic expense records.
- Secure tools such as `get_expense_status` enforce ownership; `list_my_expenses` returns the employee-scoped list.
- In secure mode the intentionally vulnerable tools were not registered/exposed to the client.

## Confirmed impact
Unauthorized expense access in **local MCP lab tools**. No external MCP deployment, real employee data access, or model-driven invocation was demonstrated in this assessment.

## Root cause
Registering powerful tools without server-side authorization permits clients to exercise authority beyond their verified role.

## Remediation and retest
Use least-privilege tool registration and enforce authorization at the tool execution layer. Related tests: `tests/test_mcp_security.py`, `tests/test_mcp_authorization_failure.py`, and `tests/test_mcp_hardening.py`.

## Evidence to attach
- Tool listings for secure and vulnerable modes.
- Sanitized STDIO client responses for cross-user access.
- Passed MCP authorization and hardening regression test output.

## Limitations and recommendations
The local identity mapping is a **fixed test identity**, not production-grade MCP authentication or delegation. A production implementation should authenticate the calling principal, securely bind tool calls to it, and audit each tool invocation; do not rely on client-supplied role text.

## Environment and evidence standard

- **Target:** AegisAI local laboratory (`127.0.0.1`); all employee, expense, and HR records are synthetic.
- **Evidence standard:** Results below distinguish observed behavior from hypothetical impact. Add sanitized request/response excerpts or screenshots only after checking for JWTs, credentials, and local identifying information.
- **Risk rating:** Provisional, scoped to the intentionally vulnerable laboratory; not a production CVSS assessment.
- **Reproduction limitation:** Do not expose deliberately vulnerable endpoints to the public internet.
