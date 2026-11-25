from playwright.sync_api import expect


def test_successful_login(login_page):
    login_page.login("standard_user", "secret_sauce")
    expect(login_page.page.locator(".title")).to_have_text("Products")


def test_failed_login_wrong_password(login_page):
    login_page.login("standard_user", "wrong_password")
    error_text = login_page.get_error_message()
    assert "username and password do not match" in error_text.lower()
