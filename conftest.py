"""Фикстуры для тестов."""

import pytest
from helpers.user_api import UserAPI
from helpers.order_api import OrderAPI
from helpers.ingredient_api import IngredientAPI
from helpers.data_generator import DataGenerator


@pytest.fixture(scope="session")
def user_api():
    """Фикстура для API пользователей."""
    return UserAPI()


@pytest.fixture(scope="session")
def order_api():
    """Фикстура для API заказов."""
    return OrderAPI()


@pytest.fixture(scope="session")
def ingredient_api():
    """Фикстура для API ингредиентов."""
    return IngredientAPI()


@pytest.fixture
def user_data():
    """Фикстура для генерации данных пользователя."""
    return DataGenerator.generate_user_data()


@pytest.fixture
def registered_user(user_api, user_data):
    """
    Фикстура для создания и удаления пользователя.
    
    Yields:
        Tuple с данными пользователя и response объектом регистрации
    """
    response = user_api.register_user(
        email=user_data["email"],
        password=user_data["password"],
        name=user_data["name"]
    )
    
    yield user_data, response
    
    if response.status_code == 200 and "accessToken" in response.json():
        access_token = response.json()["accessToken"]
        user_api.delete_user(access_token)


@pytest.fixture
def authorized_user(user_api, registered_user):
    """
    Фикстура для авторизованного пользователя.
    
    Yields:
        Tuple с данными пользователя, токенами и response объектом
    """
    user_data, register_response = registered_user
    
    if register_response.status_code == 200:
        response_data = register_response.json()
        access_token = response_data.get("accessToken")
        refresh_token = response_data.get("refreshToken")
        
        yield user_data, access_token, refresh_token, register_response
    else:
        yield user_data, None, None, register_response


@pytest.fixture
def ingredient_ids(ingredient_api):
    """
    Фикстура для получения ID ингредиентов.
    
    Returns:
        Список ID ингредиентов
    """
    response = ingredient_api.get_ingredients()
    if response.status_code == 200:
        ingredients = response.json().get("data", [])
        return [ing["_id"] for ing in ingredients[:3]]
    return []
