"""Тесты для создания заказа."""

import allure
from config.settings import Config
from data.test_data import ResponseMessages


@allure.feature("Создание заказа")
class TestCreateOrder:
    """Тесты для создания заказа."""
    
    @allure.title("Создание заказа с авторизацией")
    @allure.description("Проверка успешного создания заказа авторизованным пользователем")
    def test_create_order_with_authorization_success(
        self,
        order_api,
        authorized_user,
        ingredient_ids
    ):
        """Тест создания заказа с авторизацией."""
        user_data, access_token, refresh_token, _ = authorized_user
        
        with allure.step("Создание заказа с авторизацией"):
            response = order_api.create_order(
                ingredients=ingredient_ids,
                access_token=access_token
            )
        
        with allure.step("Проверка успешного ответа"):
            assert response.status_code == Config.STATUS_CODES["OK"]
            response_data = response.json()
            assert response_data["success"] is True
            assert "order" in response_data
            assert "name" in response_data
    
    @allure.title("Создание заказа без авторизации")
    @allure.description("Проверка создания заказа без авторизации")
    def test_create_order_without_authorization(self, order_api, ingredient_ids):
        """Тест создания заказа без авторизации."""
        with allure.step("Создание заказа без авторизации"):
            response = order_api.create_order(
                ingredients=ingredient_ids,
                access_token=None
            )
        
        with allure.step("Проверка ответа"):
            assert response.status_code == Config.STATUS_CODES["OK"]
            response_data = response.json()
            assert response_data["success"] is True
    
    @allure.title("Создание заказа с ингредиентами")
    @allure.description("Проверка создания заказа с указанием ингредиентов")
    def test_create_order_with_ingredients_success(
        self,
        order_api,
        authorized_user,
        ingredient_ids
    ):
        """Тест создания заказа с ингредиентами."""
        user_data, access_token, refresh_token, _ = authorized_user
        
        with allure.step("Создание заказа с ингредиентами"):
            response = order_api.create_order(
                ingredients=ingredient_ids,
                access_token=access_token
            )
        
        with allure.step("Проверка успешного ответа"):
            assert response.status_code == Config.STATUS_CODES["OK"]
            response_data = response.json()
            assert response_data["success"] is True
            assert "name" in response_data
            assert "order" in response_data
