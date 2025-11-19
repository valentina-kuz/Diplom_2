"""Тесты для проверки ошибок при создании заказа."""

import allure
from config.settings import Config
from data.test_data import ResponseMessages


@allure.feature("Создание заказа - ошибки")
class TestCreateOrderErrors:
    """Тесты для проверки ошибок при создании заказа."""
    
    @allure.title("Создание заказа без ингредиентов")
    @allure.description("Проверка ошибки при создании заказа без указания ингредиентов")
    def test_create_order_without_ingredients_error(self, order_api, authorized_user):
        """Тест создания заказа без ингредиентов."""
        user_data, access_token, refresh_token, _ = authorized_user
        
        with allure.step("Попытка создания заказа без ингредиентов"):
            response = order_api.create_order_without_ingredients(
                access_token=access_token
            )
        
        with allure.step("Проверка ошибки"):
            assert response.status_code == Config.STATUS_CODES["BAD_REQUEST"]
            response_data = response.json()
            assert response_data["success"] is False
            assert response_data["message"] == ResponseMessages.INGREDIENTS_REQUIRED
    
    @allure.title("Создание заказа с неверным хешем ингредиентов")
    @allure.description("Проверка ошибки при создании заказа с невалидным ID ингредиента")
    def test_create_order_with_invalid_ingredient_hash_error(
        self,
        order_api,
        authorized_user
    ):
        """Тест создания заказа с неверным хешем ингредиента."""
        user_data, access_token, refresh_token, _ = authorized_user
        invalid_ingredient_ids = ["invalid_hash_123", "another_invalid_hash"]
        
        with allure.step("Попытка создания заказа с неверным хешем"):
            response = order_api.create_order(
                ingredients=invalid_ingredient_ids,
                access_token=access_token
            )
        
        with allure.step("Проверка ошибки"):
            assert response.status_code == Config.STATUS_CODES["INTERNAL_SERVER_ERROR"]
