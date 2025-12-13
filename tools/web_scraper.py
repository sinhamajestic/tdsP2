from langchain_core.tools import tool
from playwright.sync_api import sync_playwright

@tool
def get_rendered_html(url: str) -> str:
    """
    Fetches and returns the fully rendered HTML content of a given URL using a headless browser.
    Useful for extracting instructions or data from JavaScript-heavy web pages.
    """
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            # Create a new context with a realistic user agent to avoid bot detection
            context = browser.new_context(
                user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
            )
            page = context.new_page()
            page.goto(url)
            
            # Wait for the page to reach a network idle state (useful for dynamic content)
            try:
                page.wait_for_load_state("networkidle", timeout=10000)
            except Exception:
                pass  # Continue if timeout, page might still be usable

            content = page.content()
            browser.close()
            return content
    except Exception as e:
        return f"Error rendering HTML: {str(e)}"