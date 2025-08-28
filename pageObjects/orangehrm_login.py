from selenium.webdriver.common.by import By

from pageObjects.base_page import BasePage


class LoginOrangeHRM(BasePage):
    USERNAME_TEXTBOX = (By.XPATH,"//input[@name='username']")
    PASSWORD_TEXTBOX = (By.XPATH,"//input[@name='password']")
    LOGIN_BUTTON = (By.XPATH,"//button[@type='submit']")
    PROFILE_MENU=(By.XPATH,"//span[@class='oxd-userdropdown-tab']")
    LOGOUT_LINK_TEXT=(By.LINK_TEXT,"Logout")


    def __init__(self,driver):
        super().__init__(driver)

    def login(self,username,password):
        self.send_keys(self.USERNAME_TEXTBOX,username)
        self.send_keys(self.PASSWORD_TEXTBOX,password)
        self.click(self.LOGIN_BUTTON)

    def navigate_to_login_page(self, url):
        self.navigate_to(url)

    
    def logout(self):
        self.click(self.PROFILE_MENU)
        self.click(self.LOGOUT_LINK_TEXT)




        

