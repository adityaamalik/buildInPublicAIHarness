from playwright.sync_api import Page

def navigate(page: Page, url: str) -> str:
    page.goto(url)
    return "Successfully navigated to " + url

def scroll_down(page: Page, pixels: int) -> str:
    page.mouse.wheel(0, pixels)
    return (f"Successfully scrolled down {pixels} pixels")

def take_screenshot(page: Page, filename: str) -> str:
    page.screenshot(path=(filename+".png"))
    return (f"Successfully created the file {filename}.png")