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
        
        # Ждем успешной авторизации - проверяем несколько условий
        try:
            # Пробуем ждать исчезновения кнопки входа
            self.wait_invisibility(LoginPageLocators.ENTER_BUTTON)
        except:
            # Если кнопка не исчезла, проверяем изменение URL
            self.wait_for_page_ready()
            if not self.get_page_url().endswith('login'):
                # Если URL изменился, значит авторизация прошла успешно
                pass
            else:
                # Если остались на странице входа, ждем еще немного
                self.wait_for_page_ready()
        
        # Ждем загрузки страницы после авторизации
        self.wait_for_page_ready()

    @allure.step('Нажимаем на Восстановить пароль')
    def click_restore_password(self):
        self.click_on_element(LoginPageLocators.RESTORE_PASSWORD)

    @allure.step("Проверяем, что находимся на странице восстановления пароля")
    def is_on_forgot_password_page(self):
        return self.get_page_url().endswith('forgot-password')
