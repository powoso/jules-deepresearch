
from playwright.sync_api import sync_playwright
import time

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # 1. Load the page
        print("Loading page...")
        page.goto("http://localhost:8000")

        # 2. Wait for search input
        page.wait_for_selector("#query-input")

        # 3. Enter search query
        print("Entering search query...")
        page.fill("#query-input", "FastAPI web framework")

        # 4. Click search button
        page.click("button")

        # 5. Wait for results container to be visible
        print("Waiting for results...")
        try:
            # Wait for at least one result card to appear
            page.wait_for_selector("#results-list > div", state="visible", timeout=30000)

            # Wait a bit for animations to settle
            time.sleep(1)

            # 6. Take screenshot
            print("Taking screenshot...")
            page.screenshot(path="frontend_verification.png", full_page=True)
            print("Screenshot saved to frontend_verification.png")

        except Exception as e:
            print(f"Error: {e}")
            page.screenshot(path="frontend_error.png")

        browser.close()

if __name__ == "__main__":
    run()
