# Functional Testing: SauceDemo

Functional testing checks that every feature behaves according to its requirement.

| Module | Test cases | Focus |
|---|---|---|
| Login / Logout | TC-001 to TC-008 | Valid, invalid, empty, locked user, access control |
| Inventory | TC-009 to TC-012 | Listing, sorting, product detail |
| Cart | TC-013 to TC-016, TC-022 | Add, remove, badge, persistence |
| Checkout | TC-017 to TC-021 | Form validation, totals, completion |

Full steps are in `../03-Test-Cases/Test-Cases.md`; results go in `../04-Test-Execution-Reports/`.

## Techniques used
- **Equivalence partitioning**: valid user, invalid user, locked user.
- **Boundary / mandatory field checks**: each checkout field left empty one at a time.
- **Error guessing**: direct URL access, special characters in fields, rapid repeated clicks.
