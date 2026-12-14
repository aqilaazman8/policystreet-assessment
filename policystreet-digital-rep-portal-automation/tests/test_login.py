import re

import pytest
from playwright.sync_api import expect

from pages.forgot_password_page import ForgotPasswordPage

from test_data import (
    VALID_EMAIL,
    VALID_PASSWORD,
    UNREGISTERED_EMAIL,
    WRONG_PASSWORD,
    WRONG_CASE_PASSWORD,
    LOGIN_ERROR_MESSAGE,
)


@pytest.mark.smoke
def test_login_page_elements_are_displayed(login_page):
    """Login page loads with its key elements."""
    expect(login_page.heading).to_be_visible()
    expect(login_page.email_input).to_be_visible()
    expect(login_page.password_input).to_be_visible()
    expect(login_page.show_password_icon).to_be_visible()
    expect(login_page.forgot_password_link).to_be_visible()
    expect(login_page.login_button).to_be_visible()


@pytest.mark.smoke
def test_login_with_valid_credentials(login_page):
    """LGN01 - user is logged in and redirected to the main page."""
    login_page.login(VALID_EMAIL, VALID_PASSWORD)

    expect(login_page.page).to_have_url(re.compile(r"/dashboard"))


def test_login_button_disabled_when_fields_are_empty(login_page):
    """LGN02 - Login button stays disabled until both fields have input."""
    expect(login_page.login_button).to_be_disabled()

    # Email only
    login_page.enter_email(VALID_EMAIL)
    expect(login_page.login_button).to_be_disabled()

    # Password only
    login_page.enter_email("")
    login_page.enter_password(VALID_PASSWORD)
    expect(login_page.login_button).to_be_disabled()


@pytest.mark.parametrize(
    "email, password",
    [
        (VALID_EMAIL, WRONG_PASSWORD),          # LGN03 - wrong password
        (UNREGISTERED_EMAIL, VALID_PASSWORD),   # LGN04 - unregistered email
        (VALID_EMAIL, WRONG_CASE_PASSWORD),     # LGN05 - password is case-sensitive
    ],
    ids=["LGN03-wrong-password", "LGN04-unregistered-email", "LGN05-wrong-case-password"],
)
def test_login_with_invalid_credentials(login_page, email, password):
    """LGN03, LGN04, LGN05 - generic error is shown and user stays on Login page."""
    login_page.login(email, password)

    expect(login_page.error_message).to_have_text(LOGIN_ERROR_MESSAGE)
    expect(login_page.page).to_have_url(re.compile(r"/login"))


def test_password_is_masked_by_default(login_page):
    """LGN06 - password characters are hidden."""
    login_page.enter_password(VALID_PASSWORD)

    expect(login_page.password_input).to_have_attribute("type", "password")


def test_show_hide_password_toggle(login_page):
    """LGN07 - eye icon shows the password, clicking again hides it."""
    login_page.enter_password(VALID_PASSWORD)

    login_page.click_show_password()
    expect(login_page.password_input).to_have_attribute("type", "text")

    login_page.click_show_password()
    expect(login_page.password_input).to_have_attribute("type", "password")
    expect(login_page.password_input).to_have_value(VALID_PASSWORD)


def test_protected_page_redirects_to_login(page):
    """LGN08 - opening a portal page without logging in goes back to Login."""
    page.goto("/dashboard")

    expect(page).to_have_url(re.compile(r"/login"))


def test_navigate_to_forgot_password(login_page):
    """LGN09 - Forgot password? link opens the Forgot Password page."""
    login_page.click_forgot_password()

    forgot_password_page = ForgotPasswordPage(login_page.page)
    expect(login_page.page).to_have_url(re.compile(r"/forgot-password"))
    expect(forgot_password_page.heading).to_be_visible()
    expect(forgot_password_page.email_input).to_be_empty()
