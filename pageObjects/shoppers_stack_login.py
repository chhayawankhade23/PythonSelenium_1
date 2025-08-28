import time

from selenium.webdriver.common.by import By

from pageObjects.base_page import BasePage


class ShoppersStackLogin(BasePage):

    EMAIL_INPUT_TEXT = (By.XPATH,"//input[@id='Email']")
    PASSWORD_INPUT_TEXT = (By.XPATH,"//input[@id='Password']")
    LOGIN_BUTTON = (By.XPATH,"//button[@type='submit']")
    INVENTORY_PAGE_HEADER = (By.XPATH, "//*[@id='root']/section[1]/article/div[3]/h3")
    PROFILE_BUTTON= (By.XPATH,"//*[@id='root']/section[1]/article/div[3]/div[1]/button/span[1]/div")
    LOGOUT_BUTTON= (By.XPATH,"//*[@id='account-menu']/div[3]/ul/li[7]")

    def __init__(self,driver):
        super().__init__(driver)

    def login(self,email,password):
        self.send_keys(self.EMAIL_INPUT_TEXT,email)
        self.send_keys(self.PASSWORD_INPUT_TEXT,password)
        self.click(self.LOGIN_BUTTON)

    def navigate_to_login_page(self, url):
        self.navigate_to(url)

    def is_login_successful(self):
        return self.is_visible(self.INVENTORY_PAGE_HEADER, timeout=5)

    def logout(self):
        self.click(self.PROFILE_BUTTON)
        self.click(self.LOGOUT_BUTTON)



