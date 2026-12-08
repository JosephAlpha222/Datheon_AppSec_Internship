
# Task 1 — IDOR Remediation Verification

## Environment
- Target: Local Datheon IDOR Training API
- Host: 127.0.0.1
- Port: 5000
- Testing environment: Authorized local lab

## Original vulnerability
The API allowed authenticated users to access other users' orders by manipulating order IDs and user IDs.

## Remediation
- Enforced server-side object ownership checks.
- Derived user identity from the authenticated account.
- Ignored client-supplied user_id for authorization decisions.
- Returned 404 for inaccessible or nonexistent orders.

## Verification results

| Test | Expected result | Actual result |
|---|---|---|
| Unauthenticated request | 401 | Record actual result |
| Alice accesses own order | 200 | Record actual result |
| Alice accesses Bob's order | 404 | Record actual result |
| Alice changes user_id | Only Alice's orders | Record actual result |
| Bob accesses Alice's order | 404 | Record actual result |
| Bob accesses own order | 200 | Record actual result |

## Automated testing
Test framework: pytest

Test count: 6

Result: Record actual pytest output.

## Conclusion
The remediation is designed to enforce object-level authorization. Final verification is based on the captured HTTP responses and automated test output.
