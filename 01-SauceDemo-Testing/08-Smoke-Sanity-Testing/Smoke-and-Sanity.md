# Smoke and Sanity Testing: SauceDemo

## Smoke test (is the build stable enough to test further?)
Run on every new build, takes about 5 minutes.

| # | Check | TC ID |
|---|---|---|
| 1 | Site loads and login page is visible | n/a |
| 2 | Valid user can log in | TC-001 |
| 3 | Products are displayed | TC-009 |
| 4 | A product can be added to cart | TC-013 |
| 5 | Checkout can be completed | TC-017 |
| 6 | User can log out | TC-007 |

**Decision:** if any step fails, reject the build and report back; do not continue with detailed testing.

## Sanity test (is the specific fix / change working?)
Run after a small change or bug fix, focused on the changed area only.

Example: a fix is released for the checkout postal code validation.
1. Re-run TC-020 (the bug scenario).
2. Quickly run TC-017, TC-018, TC-019 (neighbouring checkout behaviour).
3. If these pass, proceed to full regression.

## Smoke vs Sanity
| | Smoke | Sanity |
|---|---|---|
| Scope | Broad, shallow | Narrow, deep |
| When | New build | After a fix / small change |
| Goal | Is the build testable? | Is the change correct? |
