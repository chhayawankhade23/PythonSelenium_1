# import allure
#
# from pageObjects.shoppers_stack_login import ShoppersStackLogin
# from testCases.base_test import BaseTest
# from config.environment import Environment
#
#
# class TestShoppersStackLogin(BaseTest):
#
#     @allure.feature("Login Feature")
#     @allure.story("Valid Login")
#     @allure.severity(allure.severity_level.CRITICAL)
#
#     def test_login(self):
#         login = ShoppersStackLogin(self.driver)
#         env = Environment()
#
#         self.driver.delete_all_cookies()
#         self.driver.execute_script("window.localStorage.clear();")
#         self.driver.execute_script("window.sessionStorage.clear();")
#
#         with allure.step("Navigate to login page"):
#             login.navigate_to_login_page(env.get_base_url() + "user-signin")
#
#         with allure.step("Enter valid credentials and login"):
#             username = env.get_username()
#             password = env.get_password()
#             login.login(username, password)
#
#         with allure.step("Verify login is successful"):
#             assert "ShoppersStack" in self.driver.title, f"Login failed. Current URL: {self.driver.current_url}"
#
#         with allure.step("Logging out"):
#             login.logout()