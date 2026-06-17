from playwright.sync_api import sync_playwright, expect

def test_login():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        page.goto("https://the-internet.herokuapp.com/login")

        page.fill("#username", "tomsmith")
        page.fill("#password", "SuperSecretPassword!")

        page.click("button[type='submit']")

        message = page.locator("#flash")

        expect(message).to_contain_text("You logged into a secure area!")

        print("TEST PASSED ✅")

        browser.close()

test_login()