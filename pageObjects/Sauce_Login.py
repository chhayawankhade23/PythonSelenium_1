from selenium import webdriver
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pageObjects.base_page import BasePage


class SauceLogin(BasePage):

    user_text =(By.ID,"user-name")
    password_text = (By.ID,"password")
    login_button =(By.ID,"login-button")
    # ADD_TO_CART =(By.XPATH,'//button[@id="add-to-cart-test.allthethings()-t-shirt-(red)"]')

    def __init__(self,driver):
        super().__init__(driver)


    def login(self,username,password):
        self.send_keys(self.user_text,username)
        self.send_keys(self.password_text,password)
        self.click(self.login_button)

    def navigate_to_login_page(self, url):
        self.navigate_to(url)

    def add_to_cart(self):

        add_to_cart =WebDriverWait(self.driver,10).until(EC.element_to_be_clickable((By.XPATH,'//button[@id="add-to-cart-test.allthethings()-t-shirt-(red)"]')))
        add_to_cart.click()

        cart_icon =WebDriverWait(self.driver,10).until(EC.element_to_be_clickable((By.XPATH,'//a[@data-test="shopping-cart-link"]')))
        cart_icon.click()
    def logout(self):
        logout_menu=WebDriverWait(self.driver,10).until(EC.element_to_be_clickable((By.XPATH,"//button[@id='react-burger-menu-btn']")))
        logout_menu.click()
        logout =WebDriverWait(self.driver,10).until(EC.element_to_be_clickable((By.XPATH,'//a[@id="logout_sidebar_link"]')))
        logout.click()