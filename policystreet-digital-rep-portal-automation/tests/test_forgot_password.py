import re

import pytest
from playwright.sync_api import expect

from test_data import UNREGISTERED_EMAIL, RESET_CONFIRMATION_MESSAGE


@pytest.mark.smoke
def test_forgot_password_page_elements_are_displayed(forgot_password_page):
    """Forgot Password page loads with its key elements."""
    expect(forgot_password_page.heading).to_be_visible()
    expect(forgot_password_page.email_input).to_be_visible()
    expect(forgot_password_page.reset_password_button).to_be_visible()
    expect(forgot_password_page.login_link).to_be_visible()


def test_reset_button_disabled_when_email_is_empty(forgot_password_page):
    """FPW02 - Reset Password is disabled while empty, enabled once email is entered."""
    expect(forgot_password_page.reset_password_button).to_be_disabled()

    forgot_password_page.enter_email(UNREGISTERED_EMAIL)
    expect(forgot_password_page.reset_password_button).to_be_enabled()


def test_reset_request_with_unregistered_email(forgot_password_page):
    """FPW03 - same confirmation is shown, so the user can't tell if the email exists."""
    forgot_password_page.request_reset(UNREGISTERED_EMAIL)

    expect(forgot_password_page.confirmation_message).to_contain_text(
        re.compile(RESET_CONFIRMATION_MESSAGE, re.IGNORECASE)
    )


def test_return_to_login(forgot_password_page):
    """FPW12 - Login link goes back to the Login page."""
    forgot_password_page.click_login()

    expect(forgot_password_page.page).to_have_url(re.compile(r"/login"))
