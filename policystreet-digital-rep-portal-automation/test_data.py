"""Dummy test data used by the tests.

The real email and password can be passed in with environment variables,
so they are not saved in the code.
"""
import os

# Registered test account
VALID_EMAIL = os.getenv("TEST_EMAIL", "test.rep@example.com")
VALID_PASSWORD = os.getenv("TEST_PASSWORD", "Abc12345!")

# Data for negative tests
UNREGISTERED_EMAIL = "not.registered@example.com"
WRONG_PASSWORD = "WrongPass1!"
WRONG_CASE_PASSWORD = "abc12345!"  # same as VALID_PASSWORD but lowercase "a"

# Expected messages
LOGIN_ERROR_MESSAGE = "Invalid email or password"
RESET_CONFIRMATION_MESSAGE = "we've sent an email"
