# import allure
# from config.environment import Environment
# from pageObjects.orangehrm_login import LoginOrangeHRM
# from testCases.base_test import BaseTest
#
# class TestOrangeHRM(BaseTest):
#
#     def test_login(self):
#
#         login=LoginOrangeHRM(self.driver)
#         env = Environment()
#
#         with allure.step("Navigate to login page"):
#             login.navigate_to_login_page(env.get_base_url())
#
#         with allure.step("Login with valid credentials"):
#             username = env.get_username()
#             password = env.get_password()
#             login.login(username, password)
#
#     def test_logout(self):
#         login = LoginOrangeHRM(self.driver)
#         env = Environment()
#
#         with allure.step("Navigate to login page"):
#             login.navigate_to_login_page(env.get_base_url())
#
#         with allure.step("Login with valid credentials"):
#             username = env.get_username()
#             password = env.get_password()
#             login.login(username, password)
#
#         with allure.step("Logging out"):
#             login.logout()