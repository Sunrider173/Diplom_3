import allure

from pages.base import BasePage
from locators.main_locators import MainPageLocators
from data import Urls
from selenium.common.exceptions import ElementClickInterceptedException, ElementNotInteractableException
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support import expected_conditions as EC

class MainPage(BasePage):
    @allure.step("Открываем главную страницу")
    def open(self):
        self.open_page(Urls.MAIN_URL)

    @allure.step("Кликаем на конструктор заказов")
    def click_constructor_button(self):
        self.find_element_with_visibility_wait(MainPageLocators.CONSTRUCTOR)
        self.click_on_element(MainPageLocators.CONSTRUCTOR)

    @allure.step("Находим ингредиент")
    def ingredient_found(self):
        try:
            self.find_element_with_visibility_wait(MainPageLocators.INGREDIENT_ITEM)
            return True
        except Exception as exception:
            print(exception)
            return False

    @allure.step("Кликаем на Ленту заказов")
    def click_feed_button(self):
        # Ждем загрузки страницы
        self.wait_for_page_ready()
        
        # Пробуем клик с fallback
        try:
            self.click_on_element(MainPageLocators.ORDER_FEED)
        except (ElementClickInterceptedException, ElementNotInteractableException):
            # Если клик перехвачен или элемент не интерактивен, пробуем ActionChains
            from selenium.webdriver.common.action_chains import ActionChains
            elem = self.find_element(MainPageLocators.ORDER_FEED)
            ActionChains(self.driver).move_to_element(elem).click().perform()
        
        # Ждем появления ленты заказов
        self.wait_for_element(MainPageLocators.OVER_WINDOW)

    @allure.step("Смотрим состав ингредиента")
    def ingredient_details_found(self):
        try:
            self.find_element_with_visibility_wait(MainPageLocators.INGREDIENT_DETAILS)
            return True
        except Exception as exception:
            print(exception)
            return False

    @allure.step("Закрываем окно состава ингредиента кликом на крестик")
    def click_on_cross(self):
        self.find_element_with_visibility_wait(MainPageLocators.INGREDIENT_CLOSE)
        try:
            self.click_on_element(MainPageLocators.INGREDIENT_CLOSE)
        except ElementClickInterceptedException as exception:
            print(exception)

    @allure.step('Проверка закрытия всплывающего окна')
    def close_button_invisible(self, timeout=10):
        # Ждем загрузки страницы
        self.wait_for_page_ready()
        
        # Пробуем клик с fallback для модального окна
        try:
            self.click_on_element(MainPageLocators.INGREDIENT_CLOSE)
        except (ElementClickInterceptedException, ElementNotInteractableException):
            # Если клик не работает, пробуем ActionChains
            from selenium.webdriver.common.action_chains import ActionChains
            elem = self.find_element(MainPageLocators.INGREDIENT_CLOSE)
            ActionChains(self.driver).move_to_element(elem).click().perform()
        
        # Ждем исчезновения модального окна
        overlay_locator = MainPageLocators.OVER_WINDOW
        self.wait.until(EC.invisibility_of_element_located(overlay_locator))
        
        return True

    @allure.step('Получаем значение счетчика ингредиентов в заказе')
    def ingredient_count_number(self):
        return self.get_text(MainPageLocators.INGREDIENT_COUNTER)

    @allure.step('Добавляем булку в конструктор')
    def add_fluorescent_bun(self):
        source_element = self.find_element_with_visibility_wait(MainPageLocators.BUN_FLUORESCENT)
        target_element = self.find_element_with_visibility_wait(MainPageLocators.BURGER_CONSTRUCTOR)
        self.drag_and_drop_element(source_element, target_element)

    @allure.step('Добавляем соус в конструктор')
    def add_spicy_sauce(self):
        source_element = self.find_element_with_visibility_wait(MainPageLocators.SAUCE_SPICY)
        target_element = self.find_element_with_visibility_wait(MainPageLocators.BURGER_CONSTRUCTOR)
        self.drag_and_drop_element(source_element, target_element)

    @allure.step('Переходим к соусам')
    def click_on_sauce_list(self):
        self.click_on_element(MainPageLocators.SAUCES)
        self.wait_for_element(MainPageLocators.SAUCE_SPICY)

    @allure.step('Переходим к начинкам')
    def click_on_topping_list(self):
        self.click_on_element(MainPageLocators.TOPPINGS)
        self.wait_for_element(MainPageLocators.MEAT_METEOR)

    @allure.step('Добавляем начинку в конструктор')
    def add_meat_topping(self):
        source_element = self.find_element_with_visibility_wait(MainPageLocators.MEAT_METEOR)
        target_element = self.find_element_with_visibility_wait(MainPageLocators.BURGER_CONSTRUCTOR)
        self.drag_and_drop_element(source_element, target_element)

    @allure.step("Кликаем на кнопку Личный кабинет")
    def click_profile_button(self):
        # Ждем загрузки страницы
        self.wait_for_page_ready()
        
        # Пробуем клик с fallback для кнопки профиля
        try:
            self.click_on_element(MainPageLocators.PERSONAL_ACCOUNT_BUTTON)
        except (ElementClickInterceptedException, ElementNotInteractableException):
            # Если клик не работает, пробуем ActionChains
            from selenium.webdriver.common.action_chains import ActionChains
            elem = self.find_element(MainPageLocators.PERSONAL_ACCOUNT_BUTTON)
            ActionChains(self.driver).move_to_element(elem).click().perform()
        
        # Ждем перехода на страницу входа
        self.wait_for_page_ready()

    @allure.step('Создаём заказ')
    def click_on_create_order(self):
        # Ждем загрузки страницы
        self.wait_for_page_ready()
        
        # Ждем, пока кнопка станет кликабельной
        self.wait.until(EC.element_to_be_clickable(MainPageLocators.CREATE_ORDER))
        
        # Пробуем клик с fallback для кнопки заказа
        try:
            self.click_on_element(MainPageLocators.CREATE_ORDER)
        except (ElementClickInterceptedException, ElementNotInteractableException):
            # Если клик не работает, пробуем ActionChains
            from selenium.webdriver.common.action_chains import ActionChains
            elem = self.find_element(MainPageLocators.CREATE_ORDER)
            ActionChains(self.driver).move_to_element(elem).click().perform()

    @allure.step("Ждем приготовления (пока исчезнет номер заказа по умолчанию)")
    def wait_invisibility_of_default_number(self):
        return self.wait_invisibility(MainPageLocators.DEFAULT_NUMBER)

    @allure.step('Получаем номер заказа')
    def get_order_number(self):
        self.wait_invisibility(MainPageLocators.ORDER_PREPARATION)
        self.check_no_text_in_element(MainPageLocators.ORDER_NUMBER, '9999')
        return self.get_text(MainPageLocators.ORDER_NUMBER)

    @allure.step('Получаем номер заказа (новый метод с повторными попытками)')
    def get_order_number_new(self, timeout=10):

        # Локальная функция для ожидания номера заказа отличного от дефолтного 9999
        def is_order_number_updated(driver):
            try:
                current_number = self.find_element(MainPageLocators.ORDER_NUMBER).text
                return current_number is not None and current_number and current_number != '9999'
            except Exception as exception:
                print(exception)
                return False

        try:  # Ждем, пока исчезнет надпись "Ваш заказ начали готовить"
            self.wait.until(
                EC.invisibility_of_element_located(MainPageLocators.ORDER_PREPARATION)
            )

            self.wait.until(is_order_number_updated)

            # Получаем актуальный номер заказа
            order_number_text = self.get_text(MainPageLocators.ORDER_NUMBER)
            return order_number_text.replace('#', '').strip()

        except TimeoutException:  # Если таймаут, пробуем получить текущий номер
            try:
                order_number_text = self.get_text(MainPageLocators.ORDER_NUMBER)
                return order_number_text.replace('#', '').strip()
            except:
                return "9999"

    @allure.step('Кликаем на кнопку Войти в аккаунт')
    def click_enter_account_button(self):
        self.click_on_element(MainPageLocators.ENTER_ACCOUNT_BUTTON)

    @allure.step("Безопасное закрытие модального окна")
    def safe_close_modal(self):
        # Проверяем, есть ли активное модальное окно
        overlays = self.find_elements(MainPageLocators.OVER_WINDOW)
        if overlays:
            # Кликаем на кнопку закрытия
            self.click_on_element(MainPageLocators.INGREDIENT_CLOSE)
            return True
        return False
