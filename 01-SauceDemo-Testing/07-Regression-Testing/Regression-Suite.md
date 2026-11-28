# Regression Test Suite: SauceDemo

Run this suite after any build or fix to confirm existing features still work.

| Order | TC ID | Title | Run on each release? |
|---|---|---|---|
| 1 | TC-001 | Login with valid credentials | Yes |
| 2 | TC-002 | Login with wrong password | Yes |
| 3 | TC-004 | Login with both fields empty | Yes |
| 4 | TC-006 | Locked-out user login | Yes |
| 5 | TC-009 | Product list displayed | Yes |
| 6 | TC-010 | Sort by price low to high | Yes |
| 7 | TC-013 | Add single product to cart | Yes |
| 8 | TC-014 | Add multiple products | Yes |
| 9 | TC-015 | Remove product from cart | Yes |
| 10 | TC-017 | Complete checkout | Yes |
| 11 | TC-018 to TC-020 | Checkout field validation | Yes |
| 12 | TC-021 | Order total calculation | Yes |
| 13 | TC-007 | Logout | Yes |

## Rules
- Always re-test every bug that was marked Fixed (retesting) **and** the features around it (regression).
- Automated versions of these cases are in `04-Automation-Testing` (marker: `regression`).

## Regression run log
| Date | Build | Passed | Failed | Notes |
|---|---|---|---|---|
| | | | | |
