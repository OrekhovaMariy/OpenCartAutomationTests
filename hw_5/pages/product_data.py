from selenium.webdriver.common.by import By


# The class `ProductSheet` defines locators for button cart, title of product, sub menu link,
# add wish button and description
class ProductSheet:
    PRODUCT_SMARTPHONE_URL = "/en-gb/product/smartphone/htc-touch-hd"
    TITLE_OF_PRODUCT_TEXT = "HTC Touch HD"
    DESCRIPTION_TEXT = "Description"
    LINK_TEXT = "http://localhost/en-gb/product/smartphone/htc-touch-hd"
    BUTTON_CART = (By.XPATH, "//*[@id='button-cart']")
    TITLE_OF_PRODUCT = (By.XPATH, "//*[@id='content']/div[1]/div[2]/h1")
    SUB_MENU_LINK = (By.LINK_TEXT, "HTC Touch HD")
    ADD_WISH_BUTTON = (By.CSS_SELECTOR, "button[aria-label='Add to Wish List']")
    DESCRIPTION = (By.XPATH, "//*[@class='nav-link active']")
