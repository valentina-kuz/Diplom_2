"""Модуль с тестовыми данными."""


class UserTestData:
    """Тестовые данные для пользователей."""
    
    VALID_EMAIL = "test@example.com"
    VALID_PASSWORD = "password123"
    VALID_NAME = "Test User"
    
    INVALID_EMAIL = "invalid-email"
    INVALID_PASSWORD = "123"
    EMPTY_STRING = ""


class ResponseMessages:
    """Ожидаемые сообщения от API."""
    
    USER_ALREADY_EXISTS = "User already exists"
    REQUIRED_FIELDS = "Email, password and name are required fields"
    
    INCORRECT_CREDENTIALS = "email or password are incorrect"
    UNAUTHORIZED = "You should be authorised"
    
    INGREDIENTS_REQUIRED = "Ingredient ids must be provided"
    
    LOGOUT_SUCCESS = "Successful logout"
