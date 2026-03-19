from playwright.sync_api import sync_playwright

playwright = sync_playwright().start()
browser = playwright.chromium.launch(headless=False,slow_mo=4000)
page = browser.new_page()
page.goto("https://bootswatch.com/default/")

link = page.locator("a.dropdown-item").first
link.click(timeout=2_000)
link.click(force=True) #without any timeout it checks for the element and fails


browser.close()
playwright.stop()
