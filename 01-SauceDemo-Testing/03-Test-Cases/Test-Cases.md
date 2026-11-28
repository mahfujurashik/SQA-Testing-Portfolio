# Test Cases: SauceDemo

Test data: password for all users is `secret_sauce`.

| TC ID | Scenario | Title | Precondition | Steps | Test Data | Expected Result | Type |
|---|---|---|---|---|---|---|---|
| TC-001 | TS-01 | Login with valid credentials | Login page open | 1. Enter username 2. Enter password 3. Click Login | standard_user / secret_sauce | User lands on Products page | Positive |
| TC-002 | TS-02 | Login with wrong password | Login page open | 1. Enter valid username 2. Enter wrong password 3. Click Login | standard_user / wrong123 | Error: "Username and password do not match any user in this service" | Negative |
| TC-003 | TS-02 | Login with unknown username | Login page open | 1. Enter unknown username 2. Enter password 3. Click Login | abc_user / secret_sauce | Same mismatch error shown | Negative |
| TC-004 | TS-03 | Login with both fields empty | Login page open | Click Login | (empty) | Error: "Username is required" | Negative |
| TC-005 | TS-03 | Login with password empty | Login page open | 1. Enter username 2. Click Login | standard_user / (empty) | Error: "Password is required" | Negative |
| TC-006 | TS-04 | Locked-out user login | Login page open | Login as locked user | locked_out_user / secret_sauce | Error says the user has been locked out | Negative |
| TC-007 | TS-05 | Logout | Logged in | 1. Open menu 2. Click Logout | standard_user | Redirected to login page | Positive |
| TC-008 | TS-17 | Direct URL access without login | Not logged in | Open /inventory.html directly | n/a | Access denied, error shown on login page | Negative |
| TC-009 | TS-06 | Product list displayed | Logged in | Open Products page | standard_user | 6 products shown with image, name, price, Add to cart button | Positive |
| TC-010 | TS-07 | Sort by price low to high | Logged in | Select "Price (low to high)" | standard_user | Prices ascend from lowest to highest | Positive |
| TC-011 | TS-07 | Sort by name Z to A | Logged in | Select "Name (Z to A)" | standard_user | Names are in reverse alphabetical order | Positive |
| TC-012 | TS-08 | Open product detail | Logged in | Click a product name | standard_user | Detail page with correct name, price, description | Positive |
| TC-013 | TS-09 | Add single product to cart | Logged in | Click Add to cart on one product | standard_user | Button becomes Remove, cart badge shows 1 | Positive |
| TC-014 | TS-09 | Add multiple products | Logged in | Add 3 products | standard_user | Cart badge shows 3, all 3 in cart | Positive |
| TC-015 | TS-10 | Remove product from cart page | 1 item in cart | Open cart, click Remove | standard_user | Item removed, badge disappears | Positive |
| TC-016 | TS-12 | Cart persists across pages | 2 items in cart | Navigate to detail page and back | standard_user | Cart still has 2 items | Positive |
| TC-017 | TS-13 | Complete checkout | 1 item in cart | Checkout, enter info, Continue, Finish | Name: Test User, Zip: 1207 | "Thank you for your order" shown | Positive |
| TC-018 | TS-14 | Checkout without first name | At checkout info page | Leave first name empty, Continue | last/zip filled | Error: "First Name is required" | Negative |
| TC-019 | TS-14 | Checkout without last name | At checkout info page | Leave last name empty, Continue | first/zip filled | Error: "Last Name is required" | Negative |
| TC-020 | TS-14 | Checkout without postal code | At checkout info page | Leave postal code empty, Continue | first/last filled | Error: "Postal Code is required" | Negative |
| TC-021 | TS-15 | Order total calculation | 2 items in cart | Go to Overview | standard_user | Item total = sum of prices; Total = item total + tax | Positive |
| TC-022 | TS-16 | Cart empty after order | Order completed | Click Back Home, check cart | standard_user | Cart badge gone, cart is empty | Positive |
| TC-023 | TS-06 | Behaviour for problem_user | Logged in | Check images, add to cart, sort | problem_user | Record any deviations from standard_user (see bug reports) | Exploratory |

Suggested priority: High = TC-001, 002, 004, 013, 014, 017, 018-021. Medium/Low = the rest.
