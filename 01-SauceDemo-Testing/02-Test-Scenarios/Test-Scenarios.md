# Test Scenarios: SauceDemo

| ID | Module | Scenario | Priority |
|---|---|---|---|
| TS-01 | Login | Verify login with valid credentials | High |
| TS-02 | Login | Verify login fails with invalid username / password | High |
| TS-03 | Login | Verify login with empty fields shows required-field errors | High |
| TS-04 | Login | Verify locked-out user cannot log in | High |
| TS-05 | Login | Verify logout returns user to login page | Medium |
| TS-06 | Inventory | Verify all products are listed with name, price, image | High |
| TS-07 | Inventory | Verify sorting (A-Z, Z-A, price low-high, high-low) | Medium |
| TS-08 | Inventory | Verify product detail page opens and back navigation works | Medium |
| TS-09 | Cart | Verify adding one / multiple products to cart | High |
| TS-10 | Cart | Verify removing a product from cart | High |
| TS-11 | Cart | Verify cart badge count matches items added | Medium |
| TS-12 | Cart | Verify cart persists after navigating between pages | Medium |
| TS-13 | Checkout | Verify checkout with valid information | High |
| TS-14 | Checkout | Verify checkout validation for missing first name / last name / postal code | High |
| TS-15 | Checkout | Verify order overview shows correct item total, tax and total | High |
| TS-16 | Checkout | Verify order completion message is displayed | High |
| TS-17 | Access control | Verify direct URL access to inventory without login is blocked | High |
| TS-18 | Compatibility | Verify main flow in Chrome, Firefox, Edge | Medium |
| TS-19 | UI | Verify layout is usable at different window sizes | Low |
