import pytest
from playwright.sync_api import Page, expect

from pages.inventory_page import InventoryPage

PASSWORD = "secret_sauce"


@pytest.mark.smoke
@pytest.mark.regression
def test_tc001_valid_login(page: Page, login_page):
    login_page.login("standard_user", PASSWORD)
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
    expect(InventoryPage(page).title).to_have_text("Products")


@pytest.mark.negative
@pytest.mark.regression
def test_tc002_wrong_password(login_page):
    login_page.login("standard_user", "wrong123")
    expect(login_page.error).to_contain_text("do not match any user")


@pytest.mark.negative
@pytest.mark.regression
def test_tc003_unknown_user(login_page):
    login_page.login("abc_user", PASSWORD)
    expect(login_page.error).to_contain_text("do not match any user")


@pytest.mark.negative
@pytest.mark.regression
def test_tc004_empty_fields(login_page):
    login_page.login_button.click()
    expect(login_page.error).to_contain_text("Username is required")


@pytest.mark.negative
@pytest.mark.regression
def test_tc005_empty_password(login_page):
    login_page.username.fill("standard_user")
    login_page.login_button.click()
    expect(login_page.error).to_contain_text("Password is required")


@pytest.mark.negative
@pytest.mark.regression
def test_tc006_locked_out_user(login_page):
    login_page.login("locked_out_user", PASSWORD)
    expect(login_page.error).to_contain_text("locked out")


@pytest.mark.smoke
@pytest.mark.regression
def test_tc007_logout(page: Page, logged_in):
    logged_in.logout()
    expect(page).to_have_url("https://www.saucedemo.com/")


@pytest.mark.negative
@pytest.mark.regression
def test_tc008_direct_url_without_login(page: Page, login_page):
    page.goto("https://www.saucedemo.com/inventory.html")
    expect(login_page.error).to_contain_text("only access '/inventory.html' when you are logged in")
