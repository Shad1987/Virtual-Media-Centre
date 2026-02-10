from playwright.sync_api import sync_playwright

def run(playwright):
    browser = playwright.chromium.launch(headless=True)
    page = browser.new_page()
    page.goto("http://localhost:8000")

    # Check for the title
    if "Welcome to Firebase Hosting" not in page.title():
        print("Title mismatch")
        exit(1)

    # Check for the main heading
    if not page.get_by_text("Firebase Hosting Setup Complete").is_visible():
        print("Heading not found")
        exit(1)

    page.screenshot(path="verification_screenshot.png")
    browser.close()

with sync_playwright() as playwright:
    run(playwright)
