# Bug Report Template

Copy this file for every defect you find (e.g. `BUG-001.md`). Only log bugs you reproduced yourself.

| Field | Detail |
|---|---|
| Bug ID | BUG-001 |
| Title | Short, specific summary |
| Module | e.g. Cart |
| Reported by / date | _name_, _date_ |
| Environment | Browser + version, OS, URL, user account |
| Severity | Critical / High / Medium / Low |
| Priority | High / Medium / Low |
| Status | New / Open / Fixed / Closed |
| Related test case | TC-0XX |

**Preconditions**
-

**Steps to reproduce**
1.
2.
3.

**Expected result**
-

**Actual result**
-

**Attachments**
Screenshot / video: `screenshots/BUG-001.png`

---

## Worked example format (replace with a real bug you reproduce)

| Field | Detail |
|---|---|
| Bug ID | BUG-001 |
| Title | _[Cart] Short description of what goes wrong_ |
| Environment | Chrome, Windows 11, https://www.saucedemo.com, problem_user |
| Severity / Priority | Medium / Medium |
| Steps | 1. Login as problem_user 2. Click Add to cart on a product 3. Observe the button / cart badge |
| Expected | Item is added and cart badge updates |
| Actual | _What you actually saw_ |

## Areas worth checking with `problem_user` / `performance_glitch_user`
These users are designed to misbehave. Try these and log what you really observe:
- Product images (are they all correct?)
- Add to cart / Remove buttons on every product
- Sorting dropdown
- Checkout form fields (is typing into every field accepted?)
- Login / page load time for `performance_glitch_user`
