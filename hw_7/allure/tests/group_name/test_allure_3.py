import allure


@allure.epic('Test Allure 2')
@allure.feature('Shopping Cart')
@allure.story('Add product to cart')
@allure.title('Adding single product to cart')
def test_cart_add_product():
    pass


@allure.epic('Test Allure 2')
@allure.feature('Shopping Cart')
@allure.story('Remove product from cart')
@allure.title('Удаление продукта из корзины')
def test_cart_user_credentials():
    raise Exception
