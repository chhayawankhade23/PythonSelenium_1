from selenium.webdriver.common.by import By
from selenium import webdriver
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class Login:
    USERNAME_INPUT_BOX = (By.NAME, "username")
    PASSWORD_INPUT_BOX = (By.NAME, "password")
    LOGIN_BUTTON  = (By.XPATH,"//button[@type='submit']")
    LOGOUT_LINK = (By.XPATH,"//a[text()='Logout']")
    ERROR_MESSAGE=(By.XPATH,"//div[@class='oxd-alert-content oxd-alert-content--error']")

    def __init__(self, driver):
        self.driver = driver

    def setUserName(self,username):
        self.driver.find_element(*self.USERNAME_INPUT_BOX).clear()
        self.driver.find_element(*self.USERNAME_INPUT_BOX).send_keys(username)


    def setPassword(self,password):
        self.driver.find_element(*self.PASSWORD_INPUT_BOX).clear()
        self.driver.find_element(*self.PASSWORD_INPUT_BOX).send_keys(password)



    def click_submit(self):
        self.driver.find_element(*self.LOGIN_BUTTON).click()


    def login(self,username,password):
        self.setUserName(username)
        self.setPassword(password)
        self.click_submit()

    def logout(self):
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//p[@class='oxd-userdropdown-name']"))).click()

        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.LOGOUT_LINK)).click()

    def get_error_message(self):
        return WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(self.ERROR_MESSAGE)).text