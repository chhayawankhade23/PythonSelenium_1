from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from pageObjects.base_page import BasePage

class HomePage(BasePage):
    EMAIL = (By.ID, "Email")
    PASSWORD = (By.ID, "Password")
    LOGIN_BTN = (By.XPATH, "//span[@class='MuiButton-label']")
    MEN_SECTION = (By.ID, "men")
    PUMA_PRODUCT = (By.XPATH, "//span[text()='puma']")
    ADD_TO_CART_BTN = (By.XPATH, "//*[@id='root']/div[4]/div/div/div[1]/div[3]/div[2]/button")
    CART_ICON = (By.XPATH, "//a[@aria-label='cart']")

    def login(self, username, password):
        self.send_keys(self.EMAIL, username)
        self.send_keys(self.PASSWORD, password)
        self.click(self.LOGIN_BTN)

    def select_product(self):
        ActionChains(self.driver).move_to_element(
            self.driver.find_element(*self.MEN_SECTION)
        ).perform()
        WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.PUMA_PRODUCT)
        ).click()

    def add_to_cart(self):
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.ADD_TO_CART_BTN)
        ).click()

    def go_to_cart(self):
        self.click(self.CART_ICON)
