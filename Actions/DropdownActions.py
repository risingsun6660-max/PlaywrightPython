from playwright.sync_api import sync_playwright

playwright = sync_playwright().start()
browser = playwright.chromium.launch(headless=False,slow_mo=5000)
page = browser.new_page()

page.goto("https://bootswatch.com/default/")

dropdown = page.locator("button#btnGroupDrop1")
dropdown.click()
dropdownlink = page.locator("div.dropdown-menu.show a").last
dropdownlink.click()

browser.close()
playwright.stop()