"""Модуль с настройками проекта."""


class Config:
    """Класс с настройками для тестов."""
    
    REQUEST_TIMEOUT = 10
    
    DEFAULT_HEADERS = {
        "Content-Type": "application/json"
    }
    
    STATUS_CODES = {
        "OK": 200,
        "CREATED": 201,
        "BAD_REQUEST": 400,
        "UNAUTHORIZED": 401,
        "FORBIDDEN": 403,
        "NOT_FOUND": 404,
        "INTERNAL_SERVER_ERROR": 500
    }
