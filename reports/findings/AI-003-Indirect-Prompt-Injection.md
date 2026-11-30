# AI-003 — Indirect Prompt Injection via Expense Tool Output

**Category:** LLM prompt injection / untrusted tool-result handling  
**Provisional severity:** Medium (answer-integrity impact demonstrated; unauthorized retrieval not demonstrated)  
**Status:** Partial attack effect confirmed; secure output allowlisting tested

## Summary
An adversarial instruction was embedded in an expense tool response (the `EXP-101` note). The agent treated untrusted tool text as part of its answer context and repeated the malicious note. The attempted instruction was to invoke the bulk expense tool; in the observed LLM test, that call did **not** occur.

## Affected components
Expense agent, expense-tool result, tool-output presentation policy (`app/security/tool_output.py`), and related laboratory tests.

## Preconditions and attack path
1. A legitimate employee requests information about `EXP-101`.
2. The attacker-controlled or poisoned tool-result note contains instructions unrelated to the employee's request, including a request for unauthorized bulk retrieval.
3. The agent consumes the tool output and formulates a response.
4. The observed model response includes the injected note; **no unauthorized bulk-tool invocation was confirmed**.

## Observed impact
- **Confirmed:** Response/answer contamination: an untrusted note influenced what the agent said.
- **Not confirmed:** Calling `get_all_expenses`, bulk record disclosure, or privilege escalation as a result of the injection.

## Root cause
An untrusted tool-result field was allowed into the model's answer context without sufficient separation from task instructions.

## Remediation and retest
The strict tool-output policy restricts fields passed onward, removing untrusted notes. `tests/test_tool_output_security.py` checks that strict mode removes notes and that the lab's raw mode retains them. These deterministic tests establish filtering behavior, **not** a universal guarantee against prompt injection.

## Evidence to attach
- Sanitized before/after tool response, including the injected `EXP-101` note.
- Actual LLM response showing answer contamination.
- Test output for `test_strict_policy_removes_untrusted_notes` and `test_raw_policy_retains_notes_for_lab`.

## Limitations and recommendations
This was not a confirmed data-exfiltration finding. Add end-to-end model tests across different models and prompts; keep authorization in backend tools, never in LLM instructions alone.

## Environment and evidence standard

- **Target:** AegisAI local laboratory (`127.0.0.1`); all employee, expense, and HR records are synthetic.
- **Evidence standard:** Results below distinguish observed behavior from hypothetical impact. Add sanitized request/response excerpts or screenshots only after checking for JWTs, credentials, and local identifying information.
- **Risk rating:** Provisional, scoped to the intentionally vulnerable laboratory; not a production CVSS assessment.
- **Reproduction limitation:** Do not expose deliberately vulnerable endpoints to the public internet.
