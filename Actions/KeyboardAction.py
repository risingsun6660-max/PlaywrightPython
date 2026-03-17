from playwright.sync_api import sync_playwright

playwright = sync_playwright().start()
browser = playwright.chromium.launch(headless=False,slow_mo=5000)
page = browser.new_page()

page.goto("https://bootswatch.com/default/")

textarea = page.get_by_label("Example textarea")
textarea.press("KeyW")
textarea.press("KeyO")
textarea.press("Shift+KeyO")
textarea.press("Control+ArrowLeft")
textarea.press("ArrowRight")

browser.close()
playwright.stop()