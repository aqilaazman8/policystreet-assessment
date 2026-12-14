from playwright.sync_api import Page


class ForgotPasswordPage:
    """Page object for the Forgot Password page."""

    URL = "/forgot-password"

    def __init__(self, page: Page):
        self.page = page

        # Locators
        self.heading = page.get_by_role("heading", name="Forgot your password?")
        self.email_input = page.get_by_label("Your Email")
        self.reset_password_button = page.get_by_role("button", name="Reset Password")
        self.login_link = page.get_by_role("link", name="Login", exact=True)
        self.confirmation_message = page.get_by_role("status")

    def open(self):
        self.page.goto(self.URL)

    def enter_email(self, email: str):
        self.email_input.fill(email)

    def click_reset_password(self):
        self.reset_password_button.click()

    def request_reset(self, email: str):
        self.enter_email(email)
        self.click_reset_password()

    def click_login(self):
        self.login_link.click()
