import allure
import pytest
from selenium import webdriver
import time

from config.environment import Environment
from pageObjects.add_to_cart import ProductPage
from pageObjects.add_to_cartpage import CartPage

from testCases.base_test import BaseTest

# class TestCart(BaseTest):
#
#     def test_cart(self):
#         product = ProductPage(self.driver)
#         env = Environment()
#
#         with allure.step("Navigate to login page"):
#             product.navigate_to_login_page(env.get_base_url())

