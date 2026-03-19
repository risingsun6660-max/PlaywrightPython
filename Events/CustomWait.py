from playwright.sync_api import sync_playwright

playwright = sync_playwright().start()
browser = playwright.chromium.launch(headless=False,slow_mo=4000)
page = browser.new_page()
page.goto("http://www.scrapethissite.com/pages/ajax-javascript/")

link = page.get_by_role("link",name="2015")
link.click()

first_film = page.locator("td.film-title").first
first_film.wait_for(state="visible") # custom waiting for the element, timeout parameter can be given

#can also use page object wait method as below
#page.wait_for_selector(selector="td.film-title")
print(first_film.inner_text())

browser.close()
playwright.stop()