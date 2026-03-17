from playwright.sync_api import sync_playwright

playwright = sync_playwright().start()
browser = playwright.chromium.launch(headless=False,slow_mo=3000)
page = browser.new_page()

page.goto("https://bootswatch.com/default/")

valid_input = page.get_by_placeholder("Enter email").first

valid_input.fill("me@test.com")
valid_input.clear()

valid_input.type("me@test.com")
valid_input.type("me@test.com",delay=200)

input_text = page.get_by_label("Valid input").first
print(input_text.input_value()) #gets the text inside the input field


browser.close()
playwright.stop()