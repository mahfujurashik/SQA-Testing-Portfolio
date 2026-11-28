import pytest
from playwright.sync_api import expect


@pytest.mark.smoke
@pytest.mark.regression
def test_tc009_products_listed(logged_in):
    expect(logged_in.items).to_have_count(6)


@pytest.mark.regression
def test_tc010_sort_price_low_to_high(logged_in):
    logged_in.sort_by("lohi")
    prices = logged_in.prices()
    assert prices == sorted(prices)


@pytest.mark.regression
def test_tc011_sort_name_z_to_a(logged_in):
    logged_in.sort_by("za")
    names = logged_in.names()
    assert names == sorted(names, reverse=True)


@pytest.mark.regression
def test_tc012_open_product_detail(page, logged_in):
    first_name = logged_in.item_names.first.inner_text()
    logged_in.item_names.first.click()
    expect(page.locator("[data-test='inventory-item-name']")).to_have_text(first_name)
