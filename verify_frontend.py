
from playwright.sync_api import sync_playwright

def run(playwright):
    browser = playwright.chromium.launch(headless=True)
    page = browser.new_page()
    page.goto("http://localhost:8000")

    # Wait for the search input to be visible
    page.wait_for_selector("#query-input")

    # Take a screenshot of the initial state
    page.screenshot(path="verification_initial.png")

    # Perform a search
    page.fill("#query-input", "FastAPI")
    page.click("button")

    # Wait for results
    try:
        page.wait_for_selector("#results-list > div", timeout=30000)
        # Take a screenshot of the results
        page.screenshot(path="verification_results.png")
    except Exception as e:
        print(f"Error waiting for results: {e}")
        page.screenshot(path="verification_error.png")

    browser.close()

with sync_playwright() as playwright:
    run(playwright)
