from hw_6.pages.base_page import BasePage


class AdminPage(BasePage):
    ADMIN_URL = "/administration"
    ADMIN_PAGE_URL = "/administration/index.php?route=common/dashboard&user_token="
    ADMIN_LINK_TEXT = "https://www.opencart.com"
    ADMIN_IMG_CRS = "http://localhost/administration/view/image/logo.png"
    PRODUCT_NAME = "Smartphone"
    MODEL = "u-1125"
    SEO = "smartphone_u_1125"
    def __init__(self, browser):
        super().__init__(browser)
        self.browser.get(self.browser.url + self.ADMIN_URL)

    def logining_in_admin(self, username_input, password_input, username, password, submit_btn):
        self.input_value(username_input, username)
        self.input_value(password_input, password)
        self.click(submit_btn)
        return self

    def get_tab_cart_name(self, tab_list_locator, index=0):
        return self.get_elements(tab_list_locator)[index].text

    def click_tab_cart(self, tab_list_locator, index=0):
        if index == 0:
            self.click(tab_list_locator)
        else:
            self.get_elements(tab_list_locator)[index].click()

    def open_admin_product_page(self, menu_catalog_locator, menu_product_locator):
        self.click(menu_catalog_locator)
        self.click(menu_product_locator)

    def select_product_for_delete(self, menu_catalog_locator, menu_product_locator, product_name_locator, filter_btn,
                                  check_box_locator):
        self.open_admin_product_page(menu_catalog_locator, menu_product_locator)
        self.input_value(product_name_locator, self.PRODUCT_NAME)
        self.click(filter_btn)
        self.click(check_box_locator)
