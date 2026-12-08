from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class LoginPage(BasePage):
    USER_NAME = (By.ID, "user-name")
    PASS_WORD = (By.ID, "password")
    LOGIN_BT = (By.ID, "login-button")

    def enter_username(self, username):
        self.enter_text(self.USER_NAME, username)

    def enter_password(self, password):
        self.enter_text(self.PASS_WORD, password)

    def click_login(self):
        self.click(self.LOGIN_BT)
