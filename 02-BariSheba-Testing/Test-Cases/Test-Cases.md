# Test Cases: BariSheba

> Template. Write real steps and expected results after you explore the site.

| TC ID | Scenario | Title | Precondition | Steps | Test Data | Expected Result | Type |
|---|---|---|---|---|---|---|---|
| TC-001 | TS-01 | _Home page loads_ | Browser open | 1. Open site URL | n/a | _Page loads without error, logo/menu visible_ | Positive |
| TC-002 | TS-03 | _Required fields on form_ | Form open | 1. Leave required fields empty 2. Submit | empty | _Validation messages shown_ | Negative |
| TC-003 | TS-05 | _Search with valid keyword_ | Search available | 1. Enter keyword 2. Search | _keyword_ | _Relevant results listed_ | Positive |
| TC-004 | TS-05 | _Search with no match_ | Search available | 1. Enter nonsense text 2. Search | `zzzzqq` | _"No result" message, no crash_ | Negative |
| TC-005 | TS-08 | _Menu links work_ | Home open | Click each menu item | n/a | _Each opens correct page_ | Positive |
| TC-006 | TS-09 | _Mobile layout_ | Dev tools mobile view | Open pages at 390px width | n/a | _No overlapping or cut-off content_ | UI |

Add more rows (aim for 15 to 25) covering each module you listed in the scenarios.
