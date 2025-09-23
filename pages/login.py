import allure
from pages.base import BasePage
from locators.login_locators import LoginPageLocators

class LoginPage(BasePage):

    @allure.step('Вводим данные пользователя и авторизуемся')
    def login_user(self, email, password):
        # Ждем загрузки страницы
        self.wait_for_page_ready()
        
        # Вводим данные
        self.input_text(LoginPageLocators.EMAIL_FIELD, email)
        self.input_text(LoginPageLocators.PASSWORD_FIELD, password)
        
        # Кликаем на кнопку входа
        self.click_on_element(LoginPageLocators.ENTER_BUTTON)
        
        # Ждем успешной авторизации - исчезновение кнопки входа
        self.wait_invisibility(LoginPageLocators.ENTER_BUTTON)
        
        # Ждем загрузки страницы после авторизации
        self.wait_for_page_ready()

    @allure.step('Нажимаем на Восстановить пароль')
    def click_restore_password(self):
        self.click_on_element(LoginPageLocators.RESTORE_PASSWORD)
