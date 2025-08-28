from selenium import webdriver
from selenium.webdriver.common.by import By
from pageObjects.base_page import BasePage

class ProductPage(BasePage):

    PRODUCT_NAME=(By.XPATH,"//span[contains(text(), 'nike')][1]")
    ADD_TO_CART_BUTTON =(By.XPATH,'//div[contains(@class,"MuiPaper-root")][.//span[text()="nike"]]//button[@type="button"]')

    def __init__(self,driver):
        super().__init__(driver)

    def get_product(self):
        return self.driver.find_element(*self.PRODUCT_NAME).text

    def add_to_cart(self):
        self.driver.find_element(self.ADD_TO_CART_BUTTON).click()

        