from selenium.webdriver.common.by import By


class AdministrationPageLocator:
    USER_NAME = (By.CSS_SELECTOR, "#input-username")
    USER_PASSWORD = (By.NAME, "password")
    ADMIN_SUBMIT_BTN = (By.CSS_SELECTOR, "button[type='submit']")
    ADMIN_LOGOUT = (By.XPATH, "//span[text()='Logout']")
    ADMIN_DASHBOARD = (By.XPATH, "//*[@id='content'] //*[text()='Dashboard']")
    ADMIN_CATALOG = (By.XPATH, "//*[@id='menu-catalog'] //*[text()=' Catalog']")
    ADMIN_CUSTOMER = (By.XPATH, "//*[@id='menu-customer'] //*[text()=' Customers']")
    ADMIN_PRODUCTS = (By.XPATH, "//*[@id='collapse-1'] //*[text()='Products']")
    ADMIN_CUSTOMERS = (By.XPATH, "//*[@id='collapse-5'] //*[text()='Customers']")
    ADMIN_BTN_ADD_PRODUCT = (By.XPATH, "//a[@title='Add New']")
    ADMIN_BTN_DELETE_PRODUCT = (By.XPATH, "//button[@title='Delete']")
    ADMIN_FIND_PRODUCT_BY_NAME = (By.XPATH, "//input[@placeholder='Product Name']")
    ADMIN_PRODUCT_BTN_FILTER = (By.XPATH, "//button[@id='button-filter']")
    ADMIN_CHECK_BOX_OF_PRODUCT = (By.XPATH, "//*[@class='text-center'] //*[@class='form-check-input']")
    ADMIN_ADD_PRODUCT_CART = (By.XPATH, "//*[@id='content'] //*[text()=' Add Product']")
    ADMIN_FIND_TAB_LIST_OF_PRODUCT_CART = (By.XPATH, "//*[@class='nav nav-tabs'] //*[@role='presentation']")
    ADMIN_TAB_LIST_OF_PRODUCT_CART = [(By.XPATH, f"{ADMIN_FIND_TAB_LIST_OF_PRODUCT_CART[1]} //*[text()='General']"),
                                      (By.XPATH, f"{ADMIN_FIND_TAB_LIST_OF_PRODUCT_CART[1]} //*[text()='Data']"),
                                      (By.XPATH, f"{ADMIN_FIND_TAB_LIST_OF_PRODUCT_CART[1]} //*[text()='Links']"),
                                      (By.XPATH, f"{ADMIN_FIND_TAB_LIST_OF_PRODUCT_CART[1]} //*[text()='Attribute']"),
                                      (By.XPATH, f"{ADMIN_FIND_TAB_LIST_OF_PRODUCT_CART[1]} //*[text()='Option']"),
                                      (By.XPATH, f"{ADMIN_FIND_TAB_LIST_OF_PRODUCT_CART[1]} //*[text()='Subscription']"),
                                      (By.XPATH, f"{ADMIN_FIND_TAB_LIST_OF_PRODUCT_CART[1]} //*[text()='Discount']"),
                                      (By.XPATH, f"{ADMIN_FIND_TAB_LIST_OF_PRODUCT_CART[1]} //*[text()='Special']"),
                                      (By.XPATH, f"{ADMIN_FIND_TAB_LIST_OF_PRODUCT_CART[1]} //*[text()='Image']"),
                                      (By.XPATH, f"{ADMIN_FIND_TAB_LIST_OF_PRODUCT_CART[1]} //*[text()='Reward Points']"),
                                      (By.XPATH, f"{ADMIN_FIND_TAB_LIST_OF_PRODUCT_CART[1]} //*[text()='SEO']"),
                                      (By.XPATH, f"{ADMIN_FIND_TAB_LIST_OF_PRODUCT_CART[1]} //*[text()='Design']"),
                                      (By.XPATH, f"{ADMIN_FIND_TAB_LIST_OF_PRODUCT_CART[1]} //*[text()='Report']")]
    ADMIN_PRODUCT_NAME_INPUT = (By.XPATH, "//input[@placeholder='Product Name']")
    ADMIN_PRODUCT_MEGA_TAG_INPUT = (By.XPATH, "//input[@placeholder='Meta Tag Title']")
    ADMIN_PRODUCT_MODEL = (By.XPATH, "//input[@name='model']")
    ADMIN_BTN_SAVE_PRODUCT = (By.XPATH, "//button[@type='submit']")
    ADMIN_SEO_KEYWORD = (By.XPATH, "//input[@placeholder='Keyword']")


class RegistrationPageLocator:
    ALERT_WARNING = (By.XPATH, "//dirv[text()=' Warning: E-Mail Address is already registered! ']")
    REGISTRATION_FIRST_NAME_INPUT = (By.CSS_SELECTOR, "input[name=firstname]")
    REGISTRATION_LAST_NAME_INPUT = (By.XPATH, "//input[@name='lastname']")
    REGISTRATION_MAIL_INPUT = (By.XPATH, "//input[@name='email']")
    REGISTRATION_PASSWORD_INPUT = (By.XPATH, "//input[@name='password']")
    REGISTRATION_AGREE_CHECKBOX = (By.XPATH, "//input[@name='agree']")
    REGISTRATION_SUBMIT_BTN = (By.CSS_SELECTOR, "button[type='submit']")
    REGISTRATION_SUCCESS_ADDING = (By.XPATH, "//h1[text()='Your Account Has Been Created!']")


class CustomerPageLocator:
    ALERT_CUSTOMER_MODIFIED = (By.XPATH, "//div[text()=' Success: You have modified customers! ']")
    CUSTOMER = (By.XPATH, "//li[@id='menu-system']")
    CUSTOMERS = (By.XPATH, "//ul[@id='collapse-5'] //*[text()='Customers']")
    EMAIL_INPUT = (By.XPATH, "//input[@id='input-email']")
    BUTTON_FILTER = (By.XPATH, "//button[@id='button-filter']")
    EMAIL_BODY = (By.XPATH, "//tbody/tr/td[3]")
    CHECK_BOX_CUSTOMER = (By.XPATH, "//input[@name='selected[]']")
    BUTTON_DELETE = (By.XPATH, "//button[@data-bs-original-title='Delete']")
    FILTER_EMAIL_INPUT = (By.XPATH, "//input[@id='input-email']")
    FILTER_BUTTON = (By.XPATH, "//button[@id='button-filter']")
    EMAIL_FILD = (By.XPATH, "//tbody/tr/td[text()=")
    EDIT_CUSTOMER_BUTTON = (By.XPATH, "//form[@id='form-customer']/..//tr/td/div/a")
    EDIT_FORM_EMAIL_INPUT = (By.XPATH, "//input[@id='input-email']")
    SAVE_CUSTOMER_EDITION_BUTTON = (By.XPATH, "//button[@title='Save']")
    EDIT_FORM_PASSWORD_INPUT = (By.XPATH, "//input[@id='input-password']")
    EDIT_FORM_CONFIRM_INPUT = (By.XPATH, "//input[@id='input-confirm']")


class LoginPageLocator:
    ALERT_WARNING = (By.XPATH, "//dirv[text()=' Warning: No match for E-Mail Address and/or Password. ']")
    LOGIN_PAGE = (By.XPATH, "//form/h2[text()='Returning Customer']")
    LOGIN_USER_EMAIL_INPUT = (By.XPATH, "//input[@id='input-email']")
    LOGIN_USER_PASSWORD_INPUT = (By.XPATH, "//input[@id='input-password']")
    LOGIN_BUTTON = (By.XPATH, "//button[text()='Login']")
    LOGIN_MY_ACCOUNT = (By.XPATH, "//div/h2[text()='My Account']")
    MY_ACCOUNT_BUTTON = (By.XPATH, "//span[text()='My Account']")
    LOGOUT_BUTTON = (By.XPATH, "//li/a[text()='Logout']")
    LOGOUT_PAGE = (By.XPATH, "//div/h1[text()='Account Logout']")


class MainPageLocator:
    MAIN_SEARCH_INPUT = (By.XPATH, "//input[@name='search']")
    MAIN_SEARCH_BUTTON = (By.XPATH, "//input[@name='search']/..//button")
    SEARCH_PRODUCT_RESULT = (By.XPATH, "//a[text()=")
    WISH_LIST_WITH_1_PRODUCT_BUTTON = (By.XPATH, "//span[text()='Wish List (1)']")
    WISH_LIST_BUTTON = (By.XPATH, "//*[@id='wishlist-total']/span")


class ProductPageLocator:
    ALERT_PRODUCT_MODIFIED = (By.XPATH, "//div[@class='alert alert-success alert-dismissible']")
    ALERT_PRODUCT_SUCCESS_ADDED = (By.XPATH, "//div[text()=' Success: You have added ']")
    PRODUCT_CART = (By.XPATH, "//div/h1[text()=")
    WISH_BUTTON = (By.XPATH, "//button[@title='Add to Wish List']")
    ADD_TO_CART = (By.XPATH, "//button[@id='button-cart']")
    HEADER_CART_BUTTON = (By.XPATH, "//div[@id='header-cart']/div/button")
    SHOPPING_CART_BUTTON = (By.XPATH, "//span[text()='Shopping Cart']")


class WishListPageLocator:
    MY_WISH_LIST = (By.XPATH, "//div/h1[text()='My Wishlist']")
    PRODUCT_IN_WISH_LIST = (By.XPATH, "//td/a[text()=")
    DELETE_PRODUCT_FROM_WISH_LIST = (By.XPATH, "//button[@title='Remove']")
    ALERT_DELETE_PRODUCT_FROM_WISH_LIST = (By.XPATH, "//div[text()=' Success: You have removed an item from your wishlist ']")
    EMPTY_WISH_LIST = (By.XPATH, "//div/p[text()='Your wish list is empty.']")


class ShoppingCartLocator:
    ALERT_PRODUCT_SUCCESS_MODIFIED = (By.XPATH, "//div/div[text()=' Success: You have modified your shopping cart! ']")
    PRODUCT_IN_HEADER_SHOPPING_CART = (By.XPATH, "//td/a[text()=")
    PRODUCT_VALUE_IN_HEADER_SHOPPING_CART = (By.XPATH, "//div[@id='header-cart']/..//tr/td[3]")
    SHOPPING_CART_LINK = (By.LINK_TEXT, "Shopping Cart")
    UPDATE_BUTTON = (By.XPATH, "//button[@title='Update']")
    QUANTITY_INPUT = (By.XPATH, "//input[@name='quantity']")
    EMPTY_SHOPPING_CART = (By.XPATH, "//div/p[text()='Your shopping cart is empty!']")
    REMOVE_PRODUCT_FROM_CART = (By.XPATH, "//form/div/button[@title='Remove']")
    EMPTY_HEADER_SHOPPING_CART = (By.XPATH, "//div[@id='header-cart']/div/ul/li")
