import pytest

from pages.login_page import LoginPage
from pages.forgot_password_page import ForgotPasswordPage


@pytest.fixture
def login_page(page):
    """Opens the Login page and returns its page object."""
    login_page = LoginPage(page)
    login_page.open()
    return login_page


@pytest.fixture
def forgot_password_page(page):
    """Opens the Forgot Password page and returns its page object."""
    forgot_password_page = ForgotPasswordPage(page)
    forgot_password_page.open()
    return forgot_password_page
