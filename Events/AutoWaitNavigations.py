from playwright.sync_api import sync_playwright
from time import perf_counter

playwright = sync_playwright().start()
browser = playwright.chromium.launch(headless=False,slow_mo=4000)
page = browser.new_page()

start = perf_counter()

page.goto("https://bootswatch.com/default/",wait_until="load") #by default itll be load wait so no need to specifical put that
#page.goto("https://bootswatch.com/default/",wait_until="domcontentloaded")
#page.goto("https://bootswatch.com/default/",wait_until="commit")
#page.goto("https://bootswatch.com/default/",wait_until="networkidle")
time_taken = perf_counter() - start

print(f"...page loaded in {round(time_taken,2)}s")


browser.close()
playwright.stop()