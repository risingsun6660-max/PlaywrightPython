from playwright.sync_api import sync_playwright

playwright = sync_playwright().start()
browser = playwright.chromium.launch(headless=False,slow_mo=3000)
page = browser.new_page()
page.goto("https://bootswatch.com/default")

#identifying child based on the parent, space between parent and child
page.locator("nav.bg-dark a.nav-link.active").click()

# if the parent also is the same for multiple elements
# then we can use the direct child selector >, for direct child elements unsder the parent
page.locator("div.bs-component > ul.list-group").click()


browser.close()
playwright.stop()