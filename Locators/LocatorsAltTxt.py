from playwright.sync_api import sync_playwright

playwright = sync_playwright().start()
browser = playwright.chromium.launch(headless=False,slow_mo=3000)
page = browser.new_page()
page.goto("https://unsplash.com")

# image can be selected by the alt attribute
img = page.get_by_alt_text("White buildings with red decorations and clothes drying")
img.click()

browser.close()
playwright.stop()