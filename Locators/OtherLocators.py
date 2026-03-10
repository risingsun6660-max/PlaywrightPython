#nth locator - if there are more that one element then based on the index we can select each element

from playwright.sync_api import sync_playwright

playwright = sync_playwright().start()
browser = playwright.chromium.launch(headless=False,slow_mo=3000)
page = browser.new_page()
page.goto("https://bootswatch.com/default")

page.get_by_role('button',name="Primary").locator("nth=2").click()

page.locator("button").locator("nth=18").click()

#selecting the parent class using .. selector
page.get_by_label("Email address").locator("..")

#can select without css or xpath using locator
page.locator("id=btnGroupDrop1").highlight()

#based on visibility
page.locator("div.dropdown-menu").locator("visible=true").highlight()

#using filter based on text
page.get_by_role("heading").filter(has_text="Heading").highlight()

#using filter based on another element
page.locator("div.form-group").filter(has=page.get_by_label("Password")).highlight()

browser.close()
playwright.stop()
