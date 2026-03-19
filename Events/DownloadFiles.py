from playwright.sync_api import sync_playwright

def on_download(download):
    print("Downloaded file:",download)
    download.save_as("building.jpg")

playwright = sync_playwright().start()
browser = playwright.chromium.launch(headless=False,slow_mo=4000)
page = browser.new_page()
page.goto("http://unsplash.com/")

# image1 = page.get_by_alt_text("A small bird perched on a thin branch.")
# image1.click()
# btn = page.get_by_role("link",name="Download free")

# with page.expect_download() as download_info:
#     btn.click()

# download = download_info.value
# download.save_as("bird.jpg")

#using download event listener
page.on("download",on_download)
image2 = page.get_by_alt_text("Colorful historic buildings line a waterfront under a cloudy sky.")
image2.click()
btn = page.get_by_role("link",name="Download free")
btn.click()

browser.close()