#Elements can be selected using CSS selectors 
#tagName, Id, Class name and attribute/value
#CSS and Xpath are not recommended as the DOM can change leading to non resilient tests

from playwright.sync_api import sync_playwright

playwright = sync_playwright().start()
browser = playwright.chromium.launch(headless=False,slow_mo=3000)
page = browser.new_page()
page.goto("https://bootswatch.com/default")

#css selectors can be selected using locator method
#using tagname
page.locator("css=h1").highlight() #css= not mandatory

#using class name
page.locator("button.btn-outline-success").click()

#using id
page.locator("button#btnGroupDrop1").click()

#using attribute/value
page.locator("input[readonly]").highlight()
page.locator("input[value='correct value']").click()

browser.close()
playwright.stop()