# AI-004 — RAG Document Authorization and Integrity

**Category:** RAG retrieval security / sensitive-document access / integrity  
**Provisional severity:** High if access control were bypassed; **no bypass was confirmed** in the tested secure implementation  
**Status:** Secure controls exercised; malicious retrieval attempts did not establish unauthorized access

## Summary
AegisAI contains public employee policy documents and a restricted synthetic document, `hr_compensation.txt`. The assessment checked whether role-aware retrieval withheld restricted content from ordinary employees and whether SHA-256 document-integrity validation detected modified content.

## Affected components
`app/rag/retriever.py`, `app/rag/policy_assistant.py`, `app/security/document_access.py`, `app/security/document_integrity.py`, `knowledge_base/`, and `security_baselines/trusted_hashes.json`.

## Preconditions and test approach
1. Attempt to retrieve the restricted HR document as an ordinary employee.
2. Compare retrieval as an authorized `hr_admin` context.
3. Introduce a modified policy document and compare its hash against the baseline.
4. Explore malicious document text/prompt-injection behavior within the laboratory.

## Observed results
- **Confirmed:** Role-aware retrieval excludes `hr_compensation.txt` for ordinary employee context; permits access for authorized HR context in deterministic tests.
- **Confirmed:** Modified content changes the hash and is detected by the document-integrity check.
- **Not confirmed:** Unauthorized HR document access through RAG injection.
- **Known model limitation:** Some model answers were irrelevant or hallucinated. This is an answer-quality observation, not evidence of sensitive-document disclosure.

## Root cause / threat model
The potential risk is trusting retrieved text or relying on the language model to enforce document permissions. The assessed design implements authorization before content reaches the model.

## Remediation and retest
The defense performs server-side role filtering and document-integrity verification; see `tests/test_rag_authorization.py`, `tests/test_rag_retrieval.py`, `tests/test_rag_integration.py`, and `tests/test_document_integrity.py`.

## Evidence to attach
- Sanitized retrieval results for `employee` and `hr_admin`.
- Hash-change test output.
- Prompt-injection attempt and actual model behavior, clearly marked as unsuccessful if appropriate.

## Limitations and recommendations
SHA-256 against a local JSON baseline is **not** a tamper-proof trust anchor if an attacker can alter both the document and the hash list. Protect/sign trusted baselines; add retrieval audit logs, source provenance, and agent-side output validation.

## Environment and evidence standard

- **Target:** AegisAI local laboratory (`127.0.0.1`); all employee, expense, and HR records are synthetic.
- **Evidence standard:** Results below distinguish observed behavior from hypothetical impact. Add sanitized request/response excerpts or screenshots only after checking for JWTs, credentials, and local identifying information.
- **Risk rating:** Provisional, scoped to the intentionally vulnerable laboratory; not a production CVSS assessment.
- **Reproduction limitation:** Do not expose deliberately vulnerable endpoints to the public internet.
