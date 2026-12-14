from playwright.sync_api import Page


class LoginPage:
    """Page object for the Digital Rep Portal Login page."""

    URL = "/login"

    def __init__(self, page: Page):
        self.page = page

        # Locators
        self.heading = page.get_by_role("heading", name="Digital Rep Portal")
        self.email_input = page.get_by_label("Your Email")
        self.password_input = page.get_by_label("Your Password")
        self.show_password_icon = page.get_by_test_id("toggle-password")
        self.login_button = page.get_by_role("button", name="Login", exact=True)
        self.forgot_password_link = page.get_by_role("link", name="Forgot password?")
        self.error_message = page.get_by_role("alert")

    def open(self):
        self.page.goto(self.URL)

    def enter_email(self, email: str):
        self.email_input.fill(email)

    def enter_password(self, password: str):
        self.password_input.fill(password)

    def click_login(self):
        self.login_button.click()

    def login(self, email: str, password: str):
        self.enter_email(email)
        self.enter_password(password)
        self.click_login()

    def click_show_password(self):
        self.show_password_icon.click()

    def click_forgot_password(self):
        self.forgot_password_link.click()
