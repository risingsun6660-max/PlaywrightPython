from playwright.sync_api import sync_playwright

playwright = sync_playwright().start()
browser = playwright.chromium.launch(headless=False,slow_mo=3000)
page = browser.new_page()
page.goto("https://bootswatch.com/default")

#locator - get by role
btn = page.get_by_role("button",name="Default button")
btn.click()

heading = page.get_by_role("heading",name="Heading 2")
heading.highlight()

radio_button = page.get_by_role("radio",name="Option two can be something else and selecting it will deselect option one")
radio_button.click()

checkbox = page.get_by_role("checkbox",name="Default checkbox")
checkbox.check()

#get by label -any input field has an associated label then it can be selected using getbylabel

email = page.get_by_label("Email address")
email.fill("xyz@abc.com")

pwd = page.get_by_label("Password")
pwd.fill("12345")

txtarea = page.get_by_label("Example textarea")
txtarea.fill("sample text")

#get by placeholder
email1 = page.get_by_placeholder("Enter email")
email1.highlight()

password1 = page.get_by_placeholder("Password")
password1.highlight()

#get by text
page.get_by_text("with muted text").highlight()

page.get_by_text("Small button").highlight()

page.get_by_text("fine print").highlight() #selects the line that contains fine print
page.get_by_text("fine print", exact=True) #doesnt hightlight as there is no such text

#get by title - element can be slected based on the title attribute
page.get_by_title("attribute").highlight()

browser.close()
playwright.stop()