from playwright.sync_api import sync_playwright

playwright = sync_playwright().start()
browser = playwright.chromium.launch(headless=False,slow_mo=5000)
page = browser.new_page()

page.goto("https://bootswatch.com/default/")

select = page.get_by_label("Example select")

select.select_option("2")
select.select_option("3")
select.select_option("4")

multi_select = page.get_by_label("Example multiple select")

multi_select.select_option(["2","4"])
multi_select.select_option(["1","3"])

browser.close()
playwright.stop()