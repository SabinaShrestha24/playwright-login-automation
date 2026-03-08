import pytest
from pages.login_page import LoginPage
from utils.config import (
    BASE_URL,
    VALID_USERNAME,
    VALID_PASSWORD,
    INVALID_PASSWORD,
    EXPECTED_LOGIN_ERROR,
    EXPECTED_REQUIRED_USERNAME,
    EXPECTED_REQUIRED_PASSWORD,
)


def test_valid_login(page):
    login_page = LoginPage(page)
    login_page.navigate(BASE_URL)
    login_page.login(VALID_USERNAME, VALID_PASSWORD)

    assert "inventory" in page.url
    assert login_page.is_inventory_visible()


def test_invalid_password(page):
    login_page = LoginPage(page)
    login_page.navigate(BASE_URL)
    login_page.login(VALID_USERNAME, INVALID_PASSWORD)

    assert login_page.error_message.is_visible()
    assert login_page.get_error_message() == EXPECTED_LOGIN_ERROR


def test_empty_username(page):
    login_page = LoginPage(page)
    login_page.navigate(BASE_URL)
    login_page.login("", VALID_PASSWORD)

    assert login_page.error_message.is_visible()
    assert login_page.get_error_message() == EXPECTED_REQUIRED_USERNAME


def test_empty_password(page):
    login_page = LoginPage(page)
    login_page.navigate(BASE_URL)
    login_page.login(VALID_USERNAME, "")

    assert login_page.error_message.is_visible()
    assert login_page.get_error_message() == EXPECTED_REQUIRED_PASSWORD


@pytest.mark.parametrize(
    "username,password,expected_error",
    [
        ("", "", EXPECTED_REQUIRED_USERNAME),
        (VALID_USERNAME, INVALID_PASSWORD, EXPECTED_LOGIN_ERROR),
    ],
)
def test_negative_login_scenarios(page, username, password, expected_error):
    login_page = LoginPage(page)
    login_page.navigate(BASE_URL)
    login_page.login(username, password)

    assert login_page.error_message.is_visible()
    assert login_page.get_error_message() == expected_error