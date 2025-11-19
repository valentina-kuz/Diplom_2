"""Тесты для авторизации пользователя."""

import allure
from config.settings import Config
from data.test_data import ResponseMessages


@allure.feature("Авторизация пользователя")
class TestLoginUser:
    """Тесты для авторизации пользователя."""
    
    @allure.title("Вход под существующим пользователем")
    @allure.description("Проверка успешной авторизации зарегистрированного пользователя")
    def test_login_existing_user_success(self, user_api, registered_user):
        """Тест успешной авторизации существующего пользователя."""
        user_data, _ = registered_user
        
        with allure.step("Авторизация пользователя"):
            response = user_api.login_user(
                email=user_data["email"],
                password=user_data["password"]
            )
        
        with allure.step("Проверка успешного ответа"):
            assert response.status_code == Config.STATUS_CODES["OK"]
            response_data = response.json()
            assert response_data["success"] is True
            assert "accessToken" in response_data
            assert "refreshToken" in response_data
            assert "user" in response_data
            assert response_data["user"]["email"] == user_data["email"]
            assert response_data["user"]["name"] == user_data["name"]
    
    @allure.title("Вход с неверным логином и паролем")
    @allure.description("Проверка ошибки при авторизации с неверными данными")
    def test_login_with_incorrect_credentials_error(self, user_api):
        """Тест авторизации с неверными учетными данными."""
        with allure.step("Попытка авторизации с неверными данными"):
            response = user_api.login_user(
                email="nonexistent@example.com",
                password="wrongpassword"
            )
        
        with allure.step("Проверка ошибки"):
            assert response.status_code == Config.STATUS_CODES["UNAUTHORIZED"]
            response_data = response.json()
            assert response_data["success"] is False
            assert response_data["message"] == ResponseMessages.INCORRECT_CREDENTIALS
    
    @allure.title("Вход с неверным паролем для существующего пользователя")
    @allure.description("Проверка ошибки при авторизации с правильным email но неверным паролем")
    def test_login_with_wrong_password_error(self, user_api, registered_user):
        """Тест авторизации с неверным паролем."""
        user_data, _ = registered_user
        
        with allure.step("Попытка авторизации с неверным паролем"):
            response = user_api.login_user(
                email=user_data["email"],
                password="wrongpassword123"
            )
        
        with allure.step("Проверка ошибки"):
            assert response.status_code == Config.STATUS_CODES["UNAUTHORIZED"]
            response_data = response.json()
            assert response_data["success"] is False
            assert response_data["message"] == ResponseMessages.INCORRECT_CREDENTIALS
