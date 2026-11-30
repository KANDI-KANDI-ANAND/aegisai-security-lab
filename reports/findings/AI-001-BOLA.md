# AI-001 — Broken Object Level Authorization

## Affected Component
Expense API

## Vulnerability
Broken Object Level Authorization (BOLA)

## Security Requirement
Authenticated employees must only access expense records
they are authorized to view.

## Vulnerable Configuration
AEGISAI_LAB_MODE=vulnerable

## Attack Scenario
Employee 101 attempts to retrieve employee 205's expense.

## Evidence
(To be filled from actual test results.)

## Root Cause
The vulnerable API configuration skips object-level
authorization after authenticating the requester.

## Impact
Unauthorized disclosure of another employee's expense record.

## Remediation
Enforce ownership and role-based authorization in the backend.

## Retesting
(To be filled from actual secure-mode test results.)

## Residual Risk
(To be assessed.)