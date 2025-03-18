import allure

from diplomnaya_open_cart_project.pages.administration_page import AdministrationPage
from diplomnaya_open_cart_project.pages.alert_element import AlertElements
from selenium.common.exceptions import TimeoutException

from diplomnaya_open_cart_project.test_data.tests_data import AdministrationPageData
from diplomnaya_open_cart_project.tests.precondition_postcondition import registration_new_customer



@allure.title('Проверка избранных товаров')
def test_add_product_to_wish_list(browser, registration_new_customer):
    admin_page = AdministrationPage(browser)
    print(admin_page.browser.url)