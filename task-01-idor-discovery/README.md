x
# Task 1: Black-Box Reconnaissance & IDOR Discovery

## 1. Objective
Assess the local training API for insecure direct object references and broken object-level authorization.

## 2. Target
- Application: Datheon IDOR Training API
- Environment: Localhost
- Base URL: http://127.0.0.1:5000
- Testing authorization: Deliberately vulnerable local lab

## 3. Discovered Endpoints
- GET /api/orders
- GET /api/orders/{order_id}

## 4. Test Cases
| Test | Expected secure behaviour | Actual result |
|---|---|---|
| Unauthenticated order access | 401 Unauthorized | Pending |
| Alice accesses her order | 200 OK | Pending |
| Alice accesses Bob's order | 403 Forbidden or 404 Not Found | Pending |
| Alice changes user_id to Bob's ID | No access to Bob's data | Pending |
| Bob accesses Alice's order | 403 Forbidden or 404 Not Found | Pending |

## 5. Findings
Pending test execution.

## 6. Security Impact
Unauthorized access to another user's private order information.

## 7. Recommended Remediation
Enforce server-side object-level authorization. Derive the authenticated user's identity from the validated session or token, and verify ownership for every requested object.

## 8. Evidence
Add actual HTTP responses and screenshots after testing.

## 9. Conclusion
Pending completion of testing.
