import allure

from hw_7.pages.locators import USER_NAME, USER_PASSWORD, ADMIN_SUBMIT_BTN, LINK_OPENCART, IMG_IN_HEADER
from hw_7.pages.admin_page import AdminPage


@allure.title('Проверка наличия поля username')
def test_visibility_of_username(browser):
    page = AdminPage(browser)
    page.open(AdminPage.ADMIN_URL)
    assert page.is_present(USER_NAME)


@allure.title('Проверка наличия поля password')
def test_visibility_of_password(browser):
    page = AdminPage(browser)
    page.open(AdminPage.ADMIN_URL)
    assert page.is_present(USER_PASSWORD)


@allure.title('Проверка кликабельности кнопки авторизации')
def test_button_clickable(browser):
    page = AdminPage(browser)
    page.open(AdminPage.ADMIN_URL)
    assert page.is_element_to_be_clickable(ADMIN_SUBMIT_BTN)


@allure.title('Проверка наличия ссылки OPENCART')
def test_link_of_opencart(browser):
    page = AdminPage(browser)
    page.open(AdminPage.ADMIN_URL)
    assert page.compare_result(plan=AdminPage.ADMIN_LINK_TEXT,
                               result=page.get_element(LINK_OPENCART).get_attribute("href"))


@allure.title('Проверка наличия иконки OPENCART')
def test_validate_image_in_header(browser):
    page = AdminPage(browser)
    page.open(AdminPage.ADMIN_URL)
    assert page.compare_result(plan="OpenCart", result=page.get_element(IMG_IN_HEADER).get_attribute("alt"))
    assert page.compare_result(plan=AdminPage.ADMIN_IMG_CRS,
                               result=page.get_element(IMG_IN_HEADER).get_attribute("src"))
