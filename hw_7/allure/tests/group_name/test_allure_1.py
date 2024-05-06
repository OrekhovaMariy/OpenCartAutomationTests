import allure


@allure.epic('Test Allure 1')
@allure.feature('Authorization')
@allure.story('Invalid credentials')
@allure.title('Authorization with wrong password')
def test_authorization_wrong_password():
    pass

@allure.epic('Test Allure 2')

@allure.feature('Authorization')
@allure.story('Invalid credentials')
@allure.title('Authorization non existing user')
def test_with_story_2_and_feature_2():
    pass
