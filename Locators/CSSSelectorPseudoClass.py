from playwright.sync_api import sync_playwright

playwright = sync_playwright().start()
browser = playwright.chromium.launch(headless=False,slow_mo=3000)
page = browser.new_page()
page.goto("https://bootswatch.com/default")

#text() psuedo class - select all matching text
page.locator("button:text('Large button')").click()#loose function in the sense it matches all the text that starts with the given text
#text-is() - exact match
page.locator("h1:text-is('Navs')").click()#selects the element with exact text

#visible - selects the visible element
page.locator("button#btnGroupDrop2").click()
page.locator("div.dropdown-menu:visible").click()

#nth-match() - selects the elemnt in the position given when there are more number of elements with the same css
page.locator(":nth-match(button.btn-primary,5)").click()

#page.locator(":nth-match(button:text('Primary')',6)")
browser.close()
playwright.stop()
