from playwright.sync_api import Page, expect


def test_successful_login(page: Page):
    # Step 1: go to the site
    page.goto("https://www.saucedemo.com/")

    # Step 2: fill login form
    page.fill("#user-name", "standard_user")
    page.fill("#password", "secret_sauce")
    page.click("#login-button")

    # Step 3: assert we landed on the products page
    expect(page.locator(".title")).to_have_text("Products")
    print("Login test passed - landed on Products page")


def test_failed_login_wrong_password(page: Page):
    page.goto("https://www.saucedemo.com/")

    page.fill("#user-name", "standard_user")
    page.fill("#password", "wrong_password")
    page.click("#login-button")

    # Assert the error message shows up
    error = page.locator("[data-test='error']")
    expect(error).to_contain_text("Username and password do not match")
    print("Negative login test passed - error message shown correctly")
