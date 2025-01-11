from selenium.webdriver.common.by import By


# admin-page
USER_NAME = (By.CSS_SELECTOR, "#input-username")
USER_PASSWORD = (By.NAME, "password")
ADMIN_SUBMIT_BTN = (By.CSS_SELECTOR, "button[type='submit']")
LINK_OPENCART = (By.XPATH, "//*[text()='OpenCart']")
IMG_IN_HEADER = (By.TAG_NAME, "img")


# catalog-smartphone
PRODUCT_CATEGORY = (By.ID, "product-category")
PRODUCT_LIST = (By.ID, "product-list")
CATALOG_LINK_TEXT = (By.LINK_TEXT, "Phones & PDAs")
CATALOG_BTN_LIST = (By.CSS_SELECTOR, "#button-list")
CATALOG_LIST_GROUP = (By.XPATH, "//*[@id='column-left']/div[1]/a")


#main-page
MAIN_MENU = (By.CSS_SELECTOR, "#menu")
MAIN_TABLETS_IN_MENU = (By.XPATH, "//*[text()='Tablets']")
MAIN_CAROUSEL_BANNER = (By.XPATH, "//*[@id='carousel-banner-0']/div[2]/div[1]/div/div/a/img")
MAIN_FEATURED = (By.XPATH, "//*[text()='Featured']")
MAIN_MY_ACCOUNT = (By.LINK_TEXT, "My Account")


#product-page
BTN_CART_PRODUCT = (By.XPATH, "//*[@id='button-cart']")
TITLE_OF_PRODUCT = (By.XPATH, "//*[@id='content']/div[1]/div[2]/h1")
PRODUCT_SUBMENU_LINK = (By.LINK_TEXT, "HTC Touch HD")
PRODUCT_DESCRIPTION = (By.XPATH, "//*[@class='nav-link active']")
PRODUCT_WISH_BTN = (By.LINK_TEXT, "HTC Touch HD")


# registration-page
REGISTRATION_TITLE = (By.XPATH, "//*[@id='content']/h1")
REGISTRATION_FIRST_NAME = (By.CSS_SELECTOR, "label[for=input-firstname]")
REGISTRATION_SUBMIT_BTN = (By.CSS_SELECTOR, "button[type='submit']")
REGISTRATION_FIRST_NAME_INPUT = (By.CSS_SELECTOR, "input[name=firstname]")
REGISTRATION_LINK_OF_LOGIN_PAGE = (By.XPATH, "//*[text()='login page']")
