from selenium import webdriver
from selenium.webdriver.common.by import By
import time

from pageObjects.base_page import BasePage

class CartPage(BasePage):

    CART_ICON =(By.ID,"cart")

    def __init__(self,driver):
        super().__init__(driver)

    def open_cart(self):
        self.driver.find_element(*self.CART_ICON).click()


