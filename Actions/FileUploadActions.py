from playwright.sync_api import sync_playwright

playwright = sync_playwright().start()
browser = playwright.chromium.launch(headless=False,slow_mo=5000)
page = browser.new_page()

page.goto("https://bootswatch.com/default/")

file_input = page.get_by_label("Default file input example")
print("file taggged")
#file_input.set_input_files("Upload.txt")
#multiple files can be uploaded as an array when that is allowed
#here multi file is not supported
# file_input.set_input_files(["C:/Users/U27444/Downloads/Upload.txt","C:/Users/Downloads/abc.txt"])


#with page context manager

with page.expect_file_chooser() as fc_info:
    file = file_input.click()

file_chooser = fc_info.value
file_chooser.set_files("D:/Upload.txt")

browser.close()
playwright.stop()