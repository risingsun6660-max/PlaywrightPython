from playwright.sync_api import sync_playwright

def on_load(page):
    print("Page Loaded",page)

def on_domContentLoad(page):
    print("Page Loaded",page)

def on_request(request):
    print("request Sent:",request)

def on_file_chooser(file_chooser):
    print("File chooser loaded")
    file_chooser.set_files("file.txt")
    
playwright = sync_playwright().start()
browser = playwright.chromium.launch(headless=False,slow_mo=6000)
page = browser.new_page()
page.on("load",on_load)
page.on("request",on_request)
page.on("filechooser",on_file_chooser)

# event listener should be before the event call
page.goto("https://bootswatch.com/default/")

# to remove the event we dont want to listen anymore
page.remove_listener("load",on_load)

#if you only want to listen the event once
page.once("domcontentloaded",on_domContentLoad)

file_input = page.get_by_label("Default file input example")
file_input.click()

browser.close()
playwright.stop()
