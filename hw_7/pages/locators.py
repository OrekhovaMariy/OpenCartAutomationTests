from selenium.webdriver.common.by import By


# admin-page
USER_NAME = (By.CSS_SELECTOR, "#input-username")
USER_PASSWORD = (By.NAME, "password")
ADMIN_SUBMIT_BTN = (By.CSS_SELECTOR, "button[type='submit']")
LINK_OPENCART = (By.XPATH, "//footer/a[text()='OpenCart']")
IMG_IN_HEADER = (By.TAG_NAME, "img")
ADMIN_DASHBOARD = (By.XPATH, "//*[@id='content'] //*[text()='Dashboard']")
ADMIN_CATALOG = (By.XPATH, "//*[@id='menu-catalog'] //*[text()=' Catalog']")
ADMIN_PRODUCTS = (By.XPATH, "//*[@id='collapse-1'] //*[text()='Products']")
ADMIN_BTN_ADD_PRODUCT = (By.XPATH, "//a[@title='Add New']")
ADMIN_BTN_DELETE_PRODUCT = (By.XPATH, "//button[@title='Delete']")
ADMIN_FIND_PRODUCT_BY_NAME = (By.XPATH, "//input[@placeholder='Product Name']")
ADMIN_BTN_FILTER = (By.XPATH, "//button[@id='button-filter']")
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


# alerts
SUCCESS_ALERT = (By.CSS_SELECTOR, ".alert-success")
# DANGEROUS_ALERT = (By.XPATH, "//*[@id='alert']/dirv")
REGISTRATION_DANGEROUS_ALERT = (By.XPATH, "//dirv[@class='alert alert-danger alert-dismissible']")

# catalog-smartphone
PRODUCT_CATEGORY = (By.ID, "product") # correct locator = (By.ID, "product-category")
PRODUCT_LIST = (By.ID, "product-list")
CATALOG_LINK_TEXT = (By.LINK_TEXT, "Phones & PDAs")
CATALOG_BTN_LIST = (By.CSS_SELECTOR, "#button-list")
CATALOG_LIST_GROUP = (By.XPATH, "//*[@id='column-left']/div[1]/a")


# currency
CURRENCY_MENU = (By.XPATH, "//form[@id='form-currency']")
CURRENCY_ICON = (By.CSS_SELECTOR, "#form-currency > div > a > strong")
CURRENCY_ITEMS = (By.CSS_SELECTOR, "#form-currency > div > ul > li > a")


#main-page
MAIN_MENU = (By.CSS_SELECTOR, "#menu")
MAIN_TABLETS_IN_MENU = (By.XPATH, "//a[text()='Tablets']")
MAIN_CAROUSEL_BANNER = (By.XPATH, "//*[@id='carousel-banner-0']/div[2]/div[1]/div/div/a/img")
MAIN_FEATURED = (By.XPATH, "//h3[text()='Fetured']") # right XPATH = "//h3[text()='Featured']"
MAIN_MY_ACCOUNT = (By.LINK_TEXT, "My Account")


#product-page
BTN_CART_PRODUCT = (By.XPATH, "//button[@id='button-cart']")
TITLE_OF_PRODUCT = (By.XPATH, "//*[@id='content']/div[1]/div[2]/h1")
PRODUCT_SUBMENU_LINK = (By.LINK_TEXT, "HTC Touch HD")
PRODUCT_DESCRIPTION = (By.XPATH, "//a[@class='nav-link active']")
PRODUCT_WISH_BTN = (By.CSS_SELECTOR, "[title='Add to Wish List']")


# registration-page
REGISTRATION_TITLE = (By.XPATH, "//div[@id='content']/h1")
REGISTRATION_FIRST_NAME = (By.CSS_SELECTOR, "label[for=input-firstname]")
REGISTRATION_SUBMIT_BTN = (By.CSS_SELECTOR, "button[type='submit']")
REGISTRATION_FIRST_NAME_INPUT = (By.CSS_SELECTOR, "input[name=firstname]")
REGISTRATION_LAST_NAME_INPUT = (By.XPATH, "//input[@name='lastname']")
REGISTRATION_MAIL_INPUT = (By.XPATH, "//input[@name='email']")
REGISTRATION_PASSWORD_INPUT = (By.XPATH, "//input[@name='password']")
REGISTRATION_AGREE_CHECKBOX = (By.XPATH, "//input[@name='agree']")
REGISTRATION_SUCCESS_ADDING = (By.LINK_TEXT, "Your Account Has Been Created!")
REGISTRATION_LINK_OF_LOGIN_PAGE = (By.LINK_TEXT, "login page")
