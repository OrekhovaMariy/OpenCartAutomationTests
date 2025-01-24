from hw_6.pages.locators import USER_NAME, USER_PASSWORD, ADMIN_SUBMIT_BTN, LINK_OPENCART, IMG_IN_HEADER
from hw_6.pages.admin_page import AdminPage


def test_visibility_of_username(browser):
    AdminPage(browser).get_element(USER_NAME)


def test_visibility_of_password(browser):
    AdminPage(browser).get_element(USER_PASSWORD)


def test_button_clickable(browser):
    AdminPage(browser).check_element_to_be_clickable(ADMIN_SUBMIT_BTN)


def test_link_of_opencart(browser):
    AdminPage(browser).check_text_to_be_present_in_element_attribute(LINK_OPENCART,
                                         "href", AdminPage.ADMIN_LINK_TEXT)


def test_validate_image_in_header(browser):
    image = AdminPage(browser).get_element(IMG_IN_HEADER)
    assert  AdminPage.ADMIN_IMG_CRS == image.get_attribute("src")
    assert  "OpenCart" == image.get_attribute("alt")
