from pages.login_page import LoginPage


def test_valid_login(driver):
    driver.get("https://www.saucedemo.com/")

    login = LoginPage(driver)
    login.enter_username("standard_user")
    login.enter_password("secret_sauce")
    login.click_login()

    assert driver.title == "Swag Labs"
