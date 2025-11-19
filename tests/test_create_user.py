"""Тесты для создания пользователя."""

import allure
import pytest
from config.settings import Config
from data.test_data import ResponseMessages


@allure.feature("Регистрация пользователя")
class TestCreateUser:
    """Тесты для регистрации пользователя."""
    
    @allure.title("Создание уникального пользователя")
    @allure.description("Проверка успешной регистрации нового пользователя")
    def test_create_unique_user_success(self, user_api, user_data):
        """Тест создания уникального пользователя."""
        with allure.step("Регистрация нового пользователя"):
            response = user_api.register_user(
                email=user_data["email"],
                password=user_data["password"],
                name=user_data["name"]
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
        
        with allure.step("Удаление созданного пользователя"):
            access_token = response_data["accessToken"]
            user_api.delete_user(access_token)
    
    @allure.title("Создание пользователя, который уже зарегистрирован")
    @allure.description("Проверка ошибки при попытке регистрации существующего пользователя")
    def test_create_existing_user_error(self, user_api, registered_user):
        """Тест создания пользователя, который уже существует."""
        user_data, _ = registered_user
        
        with allure.step("Попытка повторной регистрации"):
            response = user_api.register_user(
                email=user_data["email"],
                password=user_data["password"],
                name=user_data["name"]
            )
        
        with allure.step("Проверка ошибки"):
            assert response.status_code == Config.STATUS_CODES["FORBIDDEN"]
            response_data = response.json()
            assert response_data["success"] is False
            assert response_data["message"] == ResponseMessages.USER_ALREADY_EXISTS
    
    @allure.title("Создание пользователя без обязательного поля: {field_name}")
    @allure.description("Проверка ошибки при отсутствии обязательного поля")
    @pytest.mark.parametrize("field_name,email,password,name", [
        ("email", None, "password123", "Test User"),
        ("password", "test@example.com", None, "Test User"),
        ("name", "test@example.com", "password123", None)
    ])
    def test_create_user_missing_required_field(
        self,
        user_api,
        field_name,
        email,
        password,
        name
    ):
        """Тест создания пользователя без одного из обязательных полей."""
        with allure.step(f"Попытка регистрации без поля {field_name}"):
            response = user_api.register_user_with_missing_field(
                email=email,
                password=password,
                name=name
            )
        
        with allure.step("Проверка ошибки"):
            assert response.status_code == Config.STATUS_CODES["FORBIDDEN"]
            response_data = response.json()
            assert response_data["success"] is False
            assert response_data["message"] == ResponseMessages.REQUIRED_FIELDS
