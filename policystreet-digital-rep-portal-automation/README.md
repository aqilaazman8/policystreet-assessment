# PolicyStreet Digital Rep Portal – Login & Forgot Password UI Tests

Automated UI tests for the **Login** and **Forgot Password** pages, written with
**Playwright + Python (pytest)** using the **Page Object Model (POM)**.

The tests cover the cases marked "Automate: Yes" in my Question 1 test cases.

## Project structure

```
digital-rep-portal-tests/
├── pages/                      # Page Objects (locators + actions)
│   ├── login_page.py
│   └── forgot_password_page.py
├── tests/                      # Test cases
│   ├── test_login.py
│   └── test_forgot_password.py
├── conftest.py                 # Fixtures that open each page
├── test_data.py                # Dummy test data and expected messages
├── pytest.ini                  # Base URL and pytest settings
└── requirements.txt
```

- **pages/** – one class per page. Locators and actions (e.g. `login()`) live here,
  so if the UI changes, only the page class needs updating.
- **tests/** – only test steps and assertions, using the page objects.
- **test_data.py** – all dummy data in one place.

## Setup

**Prerequisites:** Python 3.9 or newer.

1. Go to the project folder:

   ```bash
   cd digital-rep-portal-tests
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv venv

   # macOS / Linux
   source venv/bin/activate

   # Windows
   venv\Scripts\activate
   ```

3. Install the packages:

   ```bash
   pip install -r requirements.txt
   ```

4. Install the Playwright browsers:

   ```bash
   playwright install
   ```

5. Set the URL and test account:
   - Change `base_url` in `pytest.ini` to the portal's QA/staging URL.
   - Set the test account (otherwise dummy values from `test_data.py` are used):

   ```bash
   # macOS / Linux
   export TEST_EMAIL="your.test.account@example.com"
   export TEST_PASSWORD="YourPassword1!"

   # Windows (PowerShell)
   $env:TEST_EMAIL="your.test.account@example.com"
   $env:TEST_PASSWORD="YourPassword1!"
   ```

## Running the tests

| What | Command |
| --- | --- |
| Run all tests | `pytest` |
| Show each test name | `pytest -v` |
| Watch the browser | `pytest --headed` |
| Run one file | `pytest tests/test_login.py` |
| Run one test | `pytest -k test_login_with_valid_credentials` |
| Run smoke tests only | `pytest -m smoke` |
| Use another browser | `pytest --browser firefox` or `--browser webkit` |
| Use another environment | `pytest --base-url https://another-env.example.com` |
| Save screenshots of failed tests | `pytest --screenshot only-on-failure` |

Screenshots are saved in the `test-results/` folder.

## Test coverage

| Test | Test case ID |
| --- | --- |
| `test_login_page_elements_are_displayed` | – (page load check) |
| `test_login_with_valid_credentials` | LGN01 |
| `test_login_button_disabled_when_fields_are_empty` | LGN02 |
| `test_login_with_invalid_credentials` (3 data sets) | LGN03, LGN04, LGN05 |
| `test_password_is_masked_by_default` | LGN06 |
| `test_show_hide_password_toggle` | LGN07 |
| `test_protected_page_redirects_to_login` | LGN08 |
| `test_navigate_to_forgot_password` | LGN09 |
| `test_malicious_input_is_handled_safely` (2 data sets) | TS10 |
| `test_forgot_password_page_elements_are_displayed` | – (page load check) |
| `test_reset_button_disabled_when_email_is_empty` | FPW02 |
| `test_reset_request_with_unregistered_email` | FPW03 |
| `test_return_to_login` | FPW12 |

Not automated (as explained in Question 1): language switch, WhatsApp button, and the
reset email/link flow (FPW01, FPW04–FPW11), which needs a test mailbox.

## Assumptions

Since I only had screenshots, these are assumed and may need updating:

- Page URLs: `/login`, `/forgot-password`, `/dashboard`.
- Locators use the field labels and button names seen on the screens
  (e.g. "Your Email", "Login"). The eye icon uses `data-testid="toggle-password"`.
- The login error is shown in an element with `role="alert"` and the reset
  confirmation in an element with `role="status"`.
- Expected texts are in `test_data.py`.
