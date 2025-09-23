import allure
from pages.base import BasePage
from locators.profile_locators import ProfileLocators


class ProfilePage(BasePage):

    @allure.step('Кликаем на историю заказов')
    def click_on_history(self):
        # Ждем загрузки страницы профиля
        self.wait_for_page_ready()
        
        # Кликаем на историю заказов
        self.click_on_element(ProfileLocators.ORDER_HISTORY_BUTTON)
        
        # Ждем перехода на страницу истории
        self.wait_for_page_ready()

    @allure.step('Выходим из профиля')
    def click_on_logout(self):
        # Ждем загрузки страницы профиля
        self.wait_for_page_ready()
        
        # Кликаем на выход
        self.click_on_element(ProfileLocators.LOGOUT_BUTTON)
        
        # Ждем, пока кнопка исчезнет
        self.wait_invisibility(ProfileLocators.LOGOUT_BUTTON)
        
        # Ждем загрузки страницы после выхода
        self.wait_for_page_ready()