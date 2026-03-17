from playwright.sync_api import sync_playwright

playwright = sync_playwright().start()
browser = playwright.chromium.launch(headless=False,slow_mo=3000)
page = browser.new_page()

page.goto("https://bootswatch.com/default/")

radio_button = page.get_by_label("Option two can be something else and selecting it will deselect option one")
radio_button.check()
radio_button.check() #No change to the button


checkbox = page.get_by_label("Default checkbox")
checkbox.check()
checkbox.check() #no change will be checked already

if checkbox.is_checked():
    checkbox.uncheck()

#instaed of check and uncheck we can pass true or false as below

checkbox.set_checked(True)

checkbox.set_checked(False)

#SAME WITH SWITCHES AS WELL

switch = page.get_by_label("Default switch checkbox input")
switch.check()

switch.uncheck()


browser.close()
playwright.stop()