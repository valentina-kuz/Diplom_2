"""Модуль с URL-адресами API."""


class URLs:
    """Класс с базовыми URL и эндпоинтами API."""
    
    BASE_URL = "https://stellarburgers.education-services.ru/api"
    
    REGISTER = "/auth/register"
    LOGIN = "/auth/login"
    LOGOUT = "/auth/logout"
    USER = "/auth/user"
    
    ORDERS = "/orders"
    ORDERS_ALL = "/orders/all"
    
    INGREDIENTS = "/ingredients"
