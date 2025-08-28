from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class Shoppers_Login:
    EMAIL_TEXT_BOX=(By.ID,"Email")
    PASSWORD_TEXT_BOX=(By.ID,"Password")
    LOGIN_BUTTON=(By.XPATH,"//button[@id='Login']")
    MEN_TAB=(By.XPATH,"//a[@id='men']")
    PUMA_PRODUCT = (By.XPATH, "//span[contains(text(),'puma')]")
    ADD_TO_CART = (By.XPATH, "//button[@id='Add To Cart']")


    def __init__(self, driver):
        self.driver = driver

    def setEmail(self, username):
        self.driver.find_element(*self.EMAIL_TEXT_BOX).clear()
        self.driver.find_element(*self.EMAIL_TEXT_BOX).send_keys(username)

    def setPassword(self, password):
        self.driver.find_element(*self.PASSWORD_TEXT_BOX).clear()
        self.driver.find_element(*self.PASSWORD_TEXT_BOX).send_keys(password)

    def click_submit(self):
        self.driver.find_element(*self.LOGIN_BUTTON).click()

    def login(self, username, password):
        self.setEmail(username)
        self.setPassword(password)
        self.click_submit()

    def click_men_tab(self):
        men_tab_element = WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(self.MEN_TAB))
        action = ActionChains(self.driver)
        action.move_to_element(men_tab_element).perform()
        tshirt_link = WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable((By.XPATH, "//a[text()='T-shirts']")))
        tshirt_link.click()


    def add_to_cart(self):
        WebDriverWait(self.driver, 10).until(EC.presence_of_element_located(self.PUMA_PRODUCT))
        product = self.driver.find_element(*self.PUMA_PRODUCT)
        #self.driver.execute_script("arguments[0].scrollIntoView();", product)

        WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(self.ADD_TO_CART)).click()

    def logout(self):

        profile_button = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//button[@aria-label='Account settings']")))

        profile_button.click()
        logout_button = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//li[normalize-space()='Logout']")))
        logout_button.click()

