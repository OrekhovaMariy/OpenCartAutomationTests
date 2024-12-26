from selenium.webdriver.common.by import By


# The class `CatalogSmartphone` defines locators for catalog of products, sub menu, button for making
# list of product, list group with links
class CatalogSmartphone:
    CATALOG_SMARTPHONE_URL = "/en-gb/catalog/smartphone"
    PRODUCT_CATALOG = (By.ID, "product-category")
    PRODUCT_LIST = (By.ID, "product-list")
    SUB_MENU_LINK = (By.LINK_TEXT, "Phones & PDAs")
    LIST_BUTTON = (By.CSS_SELECTOR, "#button-list")
    ACTIVE_LIST_BUTTON = "btn btn-light active"
    LIST_GROUP = (By.XPATH, "//*[@id='column-left']/div[1]/a")
    LINK_TEXT = "http://localhost/en-gb/catalog/smartphone"
    LIST_LINK_TEXT = ["http://localhost/en-gb/catalog/desktops",
                      "http://localhost/en-gb/catalog/laptop-notebook",
                      "http://localhost/en-gb/catalog/component",
                      "http://localhost/en-gb/catalog/tablet",
                      "http://localhost/en-gb/catalog/software",
                      "http://localhost/en-gb/catalog/smartphone",
                      "http://localhost/en-gb/catalog/cameras",
                      "http://localhost/en-gb/catalog/mp3-players"]
