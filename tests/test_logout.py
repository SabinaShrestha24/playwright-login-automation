from pages.login_page import LoginPage
from utils.config import BASE_URL, VALID_USERNAME, VALID_PASSWORD


def test_logout(page):

    login_page = LoginPage(page)

    # login first
    login_page.navigate(BASE_URL)
    login_page.login(VALID_USERNAME, VALID_PASSWORD)

    # verify login success
    assert "inventory" in page.url
    assert login_page.is_inventory_visible()

    # perform logout
    login_page.logout()
 
    # verify we returned to login page
    assert "saucedemo.com" in page.url