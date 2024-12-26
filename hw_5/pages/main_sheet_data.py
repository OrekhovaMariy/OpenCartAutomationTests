from selenium.webdriver.common.by import By


# The class `MainSheet` defines locators for menu, element in menu, carousel banner, Featured text
# and my account link.
class MainSheet:
    TABLETS_LINK_TEXT = "http://localhost/en-gb/catalog/tablet"
    CAROUSEL_ALT_0 = "iPhone 6"
    CAROUSEL_ALT_1 = "MacBookAir"
    MENU = (By.CSS_SELECTOR, "#menu")
    TABLETS_IN_MENU = (By.XPATH, "//*[text()='Tablets']")
    CAROUSEL_BANNER_0 = (By.XPATH, "//*[@id='carousel-banner-0']/div[2]/div[1]/div/div/a/img")
    CAROUSEL_BANNER_1 = (By.XPATH, "//*[@id='carousel-banner-0']/div[2]/div[2]/div/div/img")
    FEATURED_TEXT = (By.XPATH, "//*[text()='Featured']")
    MY_ACCOUNT = (By.LINK_TEXT, "My Account")
