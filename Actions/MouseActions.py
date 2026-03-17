from playwright.sync_api import sync_playwright

playwright = sync_playwright().start()
browser = playwright.chromium.launch(headless=False,slow_mo=3000)
page = browser.new_page()

page.goto("https://bootswatch.com/default/")

button = page.get_by_role('button',name="Block button").first

button.click()

button.dblclick()

button.click(button='right')

button.click(modifiers=["Shift"])

button.click(modifiers=["Shift","Control"])

outline_button = page.locator("button.btn-outline-primary")
outline_button.hover()

browser.close()
playwright.stop()