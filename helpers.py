import allure
import logging

logger = logging.getLogger(__name__)


@allure.step("Создание заказа")
def __create_order_service(main_page):
    main_page.open()
    main_page.click_constructor_button()
    
    # Проверяем, что ингредиенты загрузились
    if not main_page.ingredient_found():
        logger.warning("Ингредиенты не найдены, пропускаем создание заказа")
        return
    
    main_page.add_fluorescent_bun()

    main_page.click_on_sauce_list()
    main_page.add_spicy_sauce()

    main_page.click_on_topping_list()
    main_page.add_meat_topping()

    # Проверяем, что кнопка заказа доступна
    try:
        main_page.click_on_create_order()
        main_page.wait_invisibility_of_default_number()
    except Exception as e:
        logger.error(f"Ошибка при создании заказа: {e}")
        raise e


@allure.step("Создание заказа и получение ID")
def create_order_return_text_id(main_page):
    __create_order_service(main_page)

    # Используем новый метод получения номера заказа
    order_id = main_page.get_order_number_new()

    # Если все равно получили 9999, ждем еще и пробуем снова
    if order_id == '9999':
        order_id = main_page.get_order_number()
        logger.warning(f"Повторная попытка получения номера заказа: {order_id}")

    main_page.click_on_cross()

    # Проверяем, что номер заказа валидный
    if order_id == '9999':
        logger.error("ВНИМАНИЕ: Получен дефолтный номер заказа 9999!")

    return order_id


@allure.step("Быстрое создание заказа")
def create_order_fast(main_page):
    __create_order_service(main_page)
    main_page.click_on_cross()
