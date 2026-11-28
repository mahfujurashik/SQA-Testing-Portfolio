# Test Plan: SauceDemo E-commerce Web Application

| Field | Detail |
|---|---|
| Application under test | Swag Labs / SauceDemo (https://www.saucedemo.com) |
| Document version | 1.0 |
| Prepared by | _Your name_ |
| Date | _dd-mm-yyyy_ |

## 1. Objective
Verify that the core shopping flow (login, browse products, cart, checkout, logout) works as expected, and report defects found.

## 2. Scope
**In scope**
- Login / logout (all provided user types)
- Product listing, sorting, product details
- Add / remove items from cart
- Checkout (information, overview, completion)
- Basic UI and cross-browser behaviour

**Out of scope**
- Performance / load testing
- Security / penetration testing
- Real payment processing (the site has none)

## 3. Test Types
Functional, Smoke, Sanity, Regression, Compatibility, Negative, Basic UI/UX.

## 4. Test Approach
- Scenarios derived from user stories, then detailed test cases (see `03-Test-Cases`).
- Techniques: equivalence partitioning, boundary value analysis, error guessing.
- Manual execution first; stable cases automated (see `04-Automation-Testing`).
- Defects logged with steps, expected vs actual result, severity and priority.

## 5. Test Environment
| Item | Value |
|---|---|
| OS | Windows 10/11 |
| Browsers | Chrome, Firefox, Edge (latest) |
| Test data | `standard_user`, `locked_out_user`, `problem_user`, `performance_glitch_user`, password `secret_sauce` |

## 6. Entry Criteria
- Application is reachable and test accounts work.
- Test cases reviewed.

## 7. Exit Criteria
- All planned test cases executed.
- No open Critical / High defects without a decision.
- Test summary report prepared.

## 8. Defect Severity Guide
| Severity | Meaning |
|---|---|
| Critical | Core flow blocked, no workaround |
| High | Major feature broken, workaround exists |
| Medium | Feature partly affected |
| Low | Cosmetic / minor |

## 9. Risks
- Public demo site may change or be unavailable.
- Some users (`problem_user`) intentionally behave incorrectly, so results differ by user type.

## 10. Deliverables
Test plan, scenarios, test cases, execution report, bug reports, regression/smoke suites, compatibility matrix, automation scripts.
