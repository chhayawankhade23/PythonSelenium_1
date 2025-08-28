import allure

from config.environment import Environment
from pageObjects.Sauce_Login import SauceLogin
from testCases.base_test import BaseTest


class TestSauceDemo(BaseTest):


    def test_sauce_login(self):
        sauce =SauceLogin(self.driver)
        env= Environment()

        with allure.step("Navigate to login page"):
            sauce.navigate_to_login_page(env.get_base_url())

        with allure.step("Login with valid credentials"):
            username = env.get_username()
            password = env.get_password()
            sauce.login(username, password)

        with allure.step("Verify login successful"):
            assert  "Swag Labs" in self.driver.title

    def test_add_to_cart(self):
        sauce = SauceLogin(self.driver)
        env = Environment()

        with allure.step("Navigate to login page"):
            sauce.navigate_to_login_page(env.get_base_url())

        with allure.step("Login with valid credentials"):
            username = env.get_username()
            password = env.get_password()
            sauce.login(username, password)
        with allure.step("Inventory Page"):
            sauce.add_to_cart()



    def test_logout(self):
        sauce = SauceLogin(self.driver)
        env = Environment()

        with allure.step("Navigate to login page"):
            sauce.navigate_to_login_page(env.get_base_url())

        with allure.step("Login with valid credentials"):
            username = env.get_username()
            password = env.get_password()
            sauce.login(username, password)

        with allure.step("Logout"):
            sauce.logout()

