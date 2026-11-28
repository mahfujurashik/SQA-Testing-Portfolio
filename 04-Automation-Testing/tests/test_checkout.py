import pytest
from playwright.sync_api import expect

BACKPACK = "sauce-labs-backpack"


@pytest.fixture
def at_checkout_info(logged_in, cart_page):
    logged_in.add_to_cart(BACKPACK)
    logged_in.open_cart()
    cart_page.checkout()


@pytest.mark.smoke
@pytest.mark.regression
def test_tc017_complete_checkout(at_checkout_info, checkout_page):
    checkout_page.fill_info("Test", "User", "1207")
    checkout_page.finish()
    expect(checkout_page.complete_header).to_have_text("Thank you for your order!")


@pytest.mark.negative
@pytest.mark.regression
@pytest.mark.parametrize(
    "first,last,zip_code,message",
    [
        ("", "User", "1207", "First Name is required"),
        ("Test", "", "1207", "Last Name is required"),
        ("Test", "User", "", "Postal Code is required"),
    ],
    ids=["tc018-no-first-name", "tc019-no-last-name", "tc020-no-postal-code"],
)
def test_checkout_required_fields(at_checkout_info, checkout_page, first, last, zip_code, message):
    checkout_page.fill_info(first, last, zip_code)
    expect(checkout_page.error).to_contain_text(message)


@pytest.mark.regression
def test_tc021_order_total(page, at_checkout_info, checkout_page):
    checkout_page.fill_info("Test", "User", "1207")
    item_total = float(page.locator("[data-test='subtotal-label']").inner_text().split("$")[1])
    tax = float(page.locator("[data-test='tax-label']").inner_text().split("$")[1])
    total = float(page.locator("[data-test='total-label']").inner_text().split("$")[1])
    assert round(item_total + tax, 2) == total
