import pytest
from playwright.sync_api import expect

BACKPACK = "sauce-labs-backpack"
BIKE_LIGHT = "sauce-labs-bike-light"
TSHIRT = "sauce-labs-bolt-t-shirt"


@pytest.mark.smoke
@pytest.mark.regression
def test_tc013_add_single_product(logged_in):
    logged_in.add_to_cart(BACKPACK)
    expect(logged_in.cart_badge).to_have_text("1")


@pytest.mark.regression
def test_tc014_add_multiple_products(logged_in, cart_page):
    for slug in (BACKPACK, BIKE_LIGHT, TSHIRT):
        logged_in.add_to_cart(slug)
    expect(logged_in.cart_badge).to_have_text("3")
    logged_in.open_cart()
    expect(cart_page.items).to_have_count(3)


@pytest.mark.regression
def test_tc015_remove_from_cart(logged_in, cart_page):
    logged_in.add_to_cart(BACKPACK)
    logged_in.open_cart()
    cart_page.page.locator(f"[data-test='remove-{BACKPACK}']").click()
    expect(cart_page.items).to_have_count(0)
    expect(logged_in.cart_badge).to_have_count(0)
