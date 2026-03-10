# format tagname[attribute=value]
#absolute xpath - finding by traversing from the root element,begin witj /
#relative xpath - find relatively anywher in the DOM,beings with //

from playwright.sync_api import sync_playwright

playwright = sync_playwright().start()
browser = playwright.chromium.launch(headless=False,slow_mo=3000)
page = browser.new_page()
page.goto("https://bootswatch.com/default")

page.locator("xpath=//h1").highlight() #xpath= is optional
page.locator("//h1[@id='navbars']").highlight()
page.locator("//input[@readonly]").highlight()

page.locator("//h1[text()='Heading 1']").highlight()

page.locator("//h1[contains(text(),'Head')]").highlight()

page.locator("//button[contains(@class,'btn-outline-primary')]").highlight()

browser.close()
playwright.stop()
